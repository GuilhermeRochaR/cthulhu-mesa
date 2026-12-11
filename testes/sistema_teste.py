#!/usr/bin/env python3
"""
A parte dos testes automáticos que é própria do SISTEMA DE JOGO (Chamado de Cthulhu 7ª ed.):
a ficha inventada dos jogadores de teste, as regras dos dados e as rolagens que o Guardião falso faz.
O resto (testes/rodar_testes.py e testes/narrador_falso.py) é igual nas três mesas.
"""

FICHA = """# Ficha — {nome}

- Jogador: {jogador}            - Crônica: Teste
- Ocupação: Jornalista          - Era: Anos 1920
- Idade: 34                     - Sexo: feminino
- Residência: Arkham            - Nascimento: Boston

## Características (metade e um quinto: arredonde para baixo)
| Característica | Valor | Metade | Quinto |
|---|---|---|---|
| FOR | 45 | 22 | 9 |
| CON | 60 | 30 | 12 |
| TAM | 55 | 27 | 11 |
| DES | 70 | 35 | 14 |
| APA | 60 | 30 | 12 |
| INT | 75 | 37 | 15 |
| POD | 55 | 27 | 11 |
| EDU | 80 | 40 | 16 |

## Atributos
- Pontos de Vida máx.: 11   atual: {pv}
- Lesão grave: {lesao}   - Morrendo: não   - Inconsciente: não
- Sanidade inicial: 55   máx.: 99   atual: {san}
- Insanidade: nenhuma
- Sorte: 50
- Pontos de Magia máx.: 11   atual: 11
- Movimento: 9   - Dano Extra: 0   - Corpo: 0

## Perícias (valor-base entre parênteses; "x" na coluna ✓ = marcada para a fase de desenvolvimento)
| Perícia | % | ✓ |
|---|---|---|
| Encontrar (25) | 60 | {marca} |
| Escutar (20) | 45 | |
| Esquivar (metade da DES) | 35 | |
| Língua Nativa (EDU) | 80 | |
| Lutar (Briga) (25) | 25 | |
| Armas de Fogo (Pistolas) (20) | 40 | |
| Psicologia (10) | 50 | |
| Usar Bibliotecas (20) | 55 | |
| Mythos de Cthulhu (00) | 0 | — |
| Nível de Crédito (00) | 25 | — |

## Combate
| Arma | Perícia | Dano | Alcance | Ataques | Munição | Defeito |
|---|---|---|---|---|---|---|
| Desarmado | Lutar (Briga) | 1D3+DX | toque | 1 | — | — |
| Revólver .38 | Armas de Fogo (Pistolas) | 1D10 | 15 m | 1 (3) | 6 | 100 |

## Antecedentes
- Descrição pessoal: magra, sempre com um bloco de notas
- Conexão-chave: o irmão desaparecido

## Finanças
- Nível de gastos: $10   - Dinheiro: $50   - Patrimônio: $1250
"""

# como o painel de combate mostra um investigador com a ficha "ferida" (ficha(..., ferida=True))
FERIDA_NO_COMBATE = "Lesão grave · PV 4/11"

# rolagem de jogador que o Guardião falso faz no modo grupo (comando depois de "python ")
ROLAGEM_DO_JOGADOR = 'ferramentas/rolar.py teste 60 --jogador "Bia" --motivo "Encontrar"'

# rolagens de exemplo: cada uma tem de virar um cartão de dados na interface (sistema.js: lerRolagens)
ROLAGENS_EXEMPLO = [
    ["teste", "55", "--jogador", "Bia", "--motivo", "Usar Bibliotecas"],
    ["teste", "55", "--dificuldade", "dificil", "--penalidade", "1"],
    ["teste", "40", "--bonus", "2", "--forcado", "--motivo", "Escalar"],
    ["sanidade", "45", "0/1D6", "--motivo", "um carniçal"],
    ["sanidade", "50", "1/1D4+1"],
    ["dano", "1D8", "--dx", "1D4"],
    ["dano", "1D4", "--dx", "1D4", "--empala"],
    ["melhoria", "55", "--motivo", "Usar Bibliotecas"],
    ["caracteristicas"],
    ["rolar", "1D10"],
]
# o que a primeira rolagem de exemplo escreve (confere que o rolar.py funciona)
SAIDA_ROLAGEM = "TESTE 55%"


def ficha(nome, jogador="", ferida=False):
    """ferida=True: Lesão Grave com 4 de 11 PV, SAN abalada e uma perícia marcada."""
    return FICHA.format(nome=nome, jogador=jogador, pv=4 if ferida else 11, lesao="sim" if ferida else "não",
                        san=38 if ferida else 55, marca="x" if ferida else "")


def testes_dados(rolar, check, secao):
    """As regras dos dados, com dados combinados (sem sorte)."""
    secao("Dados (regras da p. 82-94, 103, 154-156)")

    def com_dados(sequencias, f):
        """Roda f() com dados combinados: cada chamada de dado() devolve a próxima sequência da lista.
        No d100, a unidade vem primeiro e depois as dezenas (um 10 no dado vale 0)."""
        filas = [list(s) for s in sequencias]
        original = rolar.dado
        rolar.dado = lambda lados, n=1: filas.pop(0)
        try:
            return f()
        finally:
            rolar.dado = original

    def res(seq, *a, **k):
        return com_dados(seq, lambda: rolar.teste(*a, **k)[1])

    check(res([[5], [4]], 55) == "SUCESSO REGULAR", "45 contra 55: sucesso Regular", res([[5], [4]], 55))
    check(res([[7], [2]], 55) == "SUCESSO SÓLIDO", "27 contra 55: Sólido (metade, arredonda para baixo)")
    check(res([[1], [1]], 55) == "SUCESSO EXTREMO", "11 contra 55: Extremo (um quinto)")
    check(res([[1], [10]], 55) == "SUCESSO CRÍTICO", "01 é sempre crítico", res([[1], [10]], 55))
    check(res([[1], [10]], 0) == "SUCESSO CRÍTICO", "01 é crítico até com perícia 0")
    check(res([[10], [10]], 55) == "DESASTRE", "00 + 0 = 100: desastre")
    check(res([[10], [10]], 120) == "DESASTRE", "100 é desastre mesmo com valor acima de 100")
    check(res([[7], [9]], 55) == "FRACASSO", "97 contra 55 (precisa de 50+): fracasso, não desastre (p. 90)")
    check(res([[6], [9]], 45) == "DESASTRE", "96 contra 45 (precisa de menos de 50): desastre")
    check(res([[6], [9]], 55, "dificil") == "DESASTRE", "96 num Difícil de 55 (precisa de 27): desastre (p. 90)")
    r = res([[0], [4]], 55, "dificil")
    check(r.startswith("FRACASSO (alcançou Regular, precisava Difícil"), "40 num Difícil de 55: fracasso, mas mostra o nível", r)
    r = com_dados([[5], [4, 1]], lambda: rolar.teste(40, bonus=1))
    check("Resultado: 15" in r[0] and r[1] == "SUCESSO SÓLIDO", "dado de bônus: fica a menor dezena (45 ou 15 -> 15)", r[0])
    r = com_dados([[5], [4, 1]], lambda: rolar.teste(40, penalidade=1))
    check("Resultado: 45" in r[0] and r[1] == "FRACASSO", "dado de penalidade: fica a maior dezena (45 ou 15 -> 45)", r[0])
    r = com_dados([[10], [10, 5]], lambda: rolar.teste(40, bonus=1))
    check("Resultado: 50" in r[0], "bônus com unidade 0: 00+0 = 100 é a pior, fica 50 (p. 91)", r[0])
    r = com_dados([[3], [2]], lambda: rolar.teste(50, bonus=1, penalidade=1))
    check("Dezenas: [20]" in r[0], "um bônus e uma penalidade se anulam: uma dezena só", r[0])
    r = com_dados([[3], [2, 6, 9]], lambda: rolar.teste(50, bonus=3))
    check("Dezenas: [20, 60, 90]" in r[0] and "no máximo 2" in r[0], "no máximo 2 dados de bônus (p. 91)", r[0])

    r = com_dados([[3], [8], [4]], lambda: rolar.sanidade(45, "0/1D6"))
    check("FRACASSO" in r[0] and "PERDE 4" in r[0] and "45 → 41" in r[0], "Sanidade: falhou, perde a jogada da direita", r[0])
    r = com_dados([[3], [2]], lambda: rolar.sanidade(45, "1/1D6"))
    check("SUCESSO" in r[0] and "PERDE 1 " in r[0], "Sanidade: passou, perde o da esquerda", r[0])
    r = com_dados([[10], [10]], lambda: rolar.sanidade(45, "1/1D4+1"))
    check("DESASTRE" in r[0] and "PERDE 5 " in r[0], "Sanidade: desastre = perda máxima (p. 155)", r[0])
    r = com_dados([[3], [8], [6]], lambda: rolar.sanidade(45, "0/1D6"))
    check("teste de INT" in r[0], "Sanidade: perder 5+ de uma vez pede teste de INT (p. 155)", r[0])
    r = com_dados([[3], [8], [3]], lambda: rolar.sanidade(40, "0/1D6", hoje=6))
    check("insanidade indefinida" in r[0], "Sanidade: 1/5 da SAN do dia = insanidade indefinida (p. 156)", r[0])
    try:
        com_dados([[3], [8]], lambda: rolar.sanidade(45, "1D6"))
        check(False, "perda de Sanidade sem barra é recusada")
    except SystemExit:
        check(True, "perda de Sanidade sem barra é recusada")

    r = com_dados([[5], [3]], lambda: rolar.dano("1D8", "1D4"))
    check("Dano: 8" in r[0], "dano: arma + dano extra", r[0])
    r = rolar.dano("1D3", "1D4", extremo=True)
    check("Dano: 7" in r[0], "sucesso Extremo sem empalar: dano máximo (1D3+1D4 = 7)", r[0])
    r = com_dados([[2]], lambda: rolar.dano("1D4", "1D4", empala=True))
    check("Dano: 10" in r[0], "empalamento: máximo + nova jogada da arma (4+4+2, p. 104)", r[0])
    r = com_dados([[1]], lambda: rolar.dano("1D6-2"))
    check("Dano: 0" in r[0], "dano nunca fica negativo", r[0])

    r = com_dados([[8], [6], [4]], lambda: rolar.melhoria(55))
    check("MELHOROU +4 (55 → 59)" in r[0], "melhoria: 68 > 55 ganha 1D10 (p. 94)", r[0])
    r = com_dados([[8], [2]], lambda: rolar.melhoria(55))
    check("NÃO MELHOROU" in r[0], "melhoria: 28 <= 55 não melhora", r[0])
    r = com_dados([[7], [9], [3]], lambda: rolar.melhoria(98))
    check("MELHOROU" in r[0], "melhoria: acima de 95 sempre melhora", r[0])
    r = com_dados([[2], [9], [4]], lambda: rolar.melhoria(88))
    check("2D6 de Sanidade" in r[0], "melhoria: chegar a 90 dá 2D6 de Sanidade", r[0])

    r = com_dados([[6, 6, 6], [1, 1, 1], [3, 4, 5], [6, 5, 4], [2, 2, 2], [6, 6], [1, 1], [3, 3], [4, 4, 4]],
                  rolar.caracteristicas)
    check("FOR 90" in r[1] and "TAM 90" in r[1] and "INT 40" in r[1] and "Sorte 60" in r[1],
          "características: 3D6×5 e (2D6+6)×5 (p. 30-31)", r[1])
    try:
        rolar.teste(50, "impossivel")
        check(False, "dificuldade desconhecida é recusada")
    except SystemExit:
        check(True, "dificuldade desconhecida é recusada")
    contagem = sum(1 for _ in range(4000) if rolar.percentil(0)[2] <= 10)
    check(250 < contagem < 560, f"d100 honesto: ~10% de 01-10 em 4000 rolagens ({contagem})")


# "- Situação: ..." que o Guardião escreve na ficha: as primeiras encerram o investigador, as outras não
SITUACOES_FIM = ["morto (sessão 3, afogado em Innsmouth)", "insanidade permanente (sessão 5, viu o que dorme)",
                 "internado para sempre no Sanatório de Arkham", "aposentado (sessão 8, abandonou a investigação)"]
SITUACOES_VIVO = ["insanidade temporária (sessão 4)", "internado por duas semanas", "ferido, no hospital"]


def testes_ficha(sistema, check):
    """A mesa lê da ficha os valores certos (é o que aparece no painel e no combate)."""
    f = sistema.ler_ficha(ficha("Teste Bia", "Bia", ferida=True), "teste-bia.md")
    cab = dict(f["cabecalho"])
    check(f["nome"] == "Teste Bia" and cab.get("Jogador") == "Bia" and cab.get("Ocupação") == "Jornalista",
          "nome, jogador e ocupação vêm do cabeçalho", cab)
    c = {x["nome"]: x["valor"] for x in f["caracteristicas"]}
    check(c == {"FOR": 45, "CON": 60, "TAM": 55, "DES": 70, "APA": 60, "INT": 75, "POD": 55, "EDU": 80},
          "as 8 características com os valores", c)
    check(f["pv"] == {"max": 11, "atual": 4} and f["lesao"] and not f["morrendo"], "PV atual/máximo e Lesão grave",
          (f["pv"], f["lesao"]))
    check(f["san"]["inicial"] == 55 and f["san"]["atual"] == 38 and f["san"]["max"] == 99, "Sanidade", f["san"])
    check(f["sorte"]["atual"] == 50 and f["pm"] == {"max": 11, "atual": 11}, "Sorte e Pontos de Magia",
          (f["sorte"], f["pm"]))
    per = {x["nome"]: x for x in f["pericias"]}
    check(per.get("Encontrar", {}).get("valor") == 60 and per["Encontrar"]["base"] == 25 and per["Encontrar"]["marcada"],
          "perícia com valor, valor-base e marca para a fase de desenvolvimento", per.get("Encontrar"))
    check(per.get("Mythos de Cthulhu", {}).get("sem_marca") and per.get("Nível de Crédito", {}).get("sem_marca"),
          "Mythos e Nível de Crédito nunca são marcados (p. 103)")
    check(any(a.get("Arma") == "Revólver .38" and a.get("Dano") == "1D10" for a in f["armas"]), "as armas da ficha",
          f["armas"])
    check(sistema.estado_ferimento(f) == FERIDA_NO_COMBATE, "a Lesão grave e os PV vão para o painel de combate",
          sistema.estado_ferimento(f))
    check(sistema.estado_ferimento(sistema.ler_ficha(ficha("Teste"), "t.md")) == "ileso", "com PV cheio: ileso")


def conferir_ficha_criada(f):
    """Uma ficha sorteada no criar-ficha.html: devolve a lista do que está fora das regras de criação (p. 30-46)."""
    p = []
    c = {x["nome"]: x["valor"] for x in f["caracteristicas"]}
    if len(c) != 8 or any(not 1 <= v <= 99 for v in c.values()):
        p.append(f"características {c}")
        return p
    if f["pv"] != {"max": (c["CON"] + c["TAM"]) // 10, "atual": (c["CON"] + c["TAM"]) // 10}:
        p.append(f"PV {f['pv']} (CON+TAM)/10")
    if f["san"]["atual"] != c["POD"] or f["san"]["inicial"] != c["POD"]:
        p.append(f"Sanidade {f['san']} ≠ POD {c['POD']}")
    if f["pm"]["max"] != c["POD"] // 5:
        p.append(f"PM {f['pm']} ≠ POD/5")
    if not 1 <= (f["sorte"]["atual"] or 0) <= 99:
        p.append(f"Sorte {f['sorte']}")
    if f["lesao"] or f["morrendo"] or f["inconsciente"]:
        p.append("nasce ferido")
    per = {x["nome"]: x["valor"] for x in f["pericias"]}
    if not per or any(not 0 <= v <= 99 for v in per.values()):
        p.append("perícias fora de 0-99")
    if per.get("Mythos de Cthulhu", 0) != 0:
        p.append("Mythos de Cthulhu acima de 0")
    if per.get("Esquivar") is not None and per["Esquivar"] < c["DES"] // 2:
        p.append(f"Esquivar {per['Esquivar']} abaixo de DES/2")
    if not dict(f["cabecalho"]).get("Ocupação"):
        p.append("sem ocupação")
    return p
