#!/usr/bin/env python3
"""
O que esta mesa tem de próprio do SISTEMA DE JOGO: Chamado de Cthulhu, 7ª edição (edição brasileira).

As mesas de Vampiro, Lobisomem e Chamado de Cthulhu usam o mesmo MOTOR (interface, modo grupo, voz, trilha,
notas, itens, combate, atualização, testes). Tudo o que muda de um jogo para outro fica em poucos arquivos:
  ferramentas/sistema.py      este: nomes, textos, leitura da ficha, climas da trilha, prompts de criação
  ferramentas/sistema.js      ficha no painel, resumo no celular e o desenho dos dados na interface
  ferramentas/sistema.css     cores e fontes da interface
  ferramentas/glossario.js    explicações ao passar o mouse
  ferramentas/rolar.py        os dados do sistema
  ferramentas/criar-ficha.html, personagens/ficha-modelo.md, regras/, modelos/, CLAUDE.md, testes/sistema_teste.py
O resto é igual nas três mesas (veja sincronizar_motor.py na pasta RPG).
"""
import re

ID = "cthulhu"
NOME = "Chamado de Cthulhu"
NOME_COMPLETO = "Chamado de Cthulhu (7ª edição)"
MESA = "Mesa de Cthulhu"
TITULO = "CHAMADO DE CTHULHU"            # topo da interface
REPO = "cthulhu-mesa"                    # nome do repositório (User-Agent das consultas ao GitHub)
PORTA = 8767                             # porta da interface (cada sistema tem a sua: dá para abrir duas mesas)

# estado-atual.md: o campo de tempo da cena e como ele aparece no painel
CAMPO_TEMPO = "Data e hora no jogo"
ROTULO_TEMPO = "Quando"
CAMPOS_CENA = ("Sessão atual", CAMPO_TEMPO, "Local", "Clima e luz", "Voz", "Trilha sonora")

# o que aparece ao lado do nome do personagem nas listas de fichas
CAMPO_DESTAQUE = "Ocupação"

# um personagem por jogador em cada crônica: outro só depois que o atual sai de jogo de vez
# (morte, ou insanidade permanente: com SAN zero o investigador deixa de ser um personagem jogador, p. 156)
FIM_PERSONAGEM = "morte ou loucura"
MORTE = re.compile(r"^[\s\-*]*Situa[çc][ãa]o\s*:\s*\**\s*(morto|morta|morte|morreu|insan[oa] para sempre|"
                   r"insanidade permanente|louc[oa] para sempre|internad[oa] para sempre|aposentad[oa])", re.I | re.M)

# o que o jogador marca junto com a ação (caixinhas 🍀 e 💪), escrito para o Guardião
OPCAO_1_SIM = "se falhar por pouco, gasta Sorte para passar (regra opcional, p. 99)"
OPCAO_1_NAO = "não gasta Sorte"
OPCAO_2_SIM = "se falhar, força o teste (p. 84): prenuncie o risco e role de novo"

# senha do modo grupo: duas palavras do clima do jogo + número
PALAVRAS_SENHA = ["tomo", "farol", "névoa", "cripta", "maré", "relíquia", "abismo", "vela", "arquivo", "sino",
                  "bruma", "selo"]

# ilustrações
ESTILO_IMAGEM = ("1920s cosmic horror illustration, Lovecraftian, pen and ink with muted sepia wash, "
                 "antique book engraving style, heavy shadows, unsettling atmosphere, grainy, no text, no letters")
GENERO_DESENHO = "ilustração de livro de horror cósmico dos anos 1920 (gravura antiga)"
TOM_IMAGEM = "sepia"   # ilustrações na tela: "pb" (preto e branco), "sepia" (gravura antiga) ou "cor" (como vieram)

# microfone (Whisper): termos do jogo para ele acertar a grafia
VOCABULARIO = ("Chamado de Cthulhu, Guardião, investigador, Sanidade, Sorte, Mythos de Cthulhu, Nível de Crédito, "
               "teste forçado, desastre, sucesso extremo, dado de bônus, dado de penalidade, Arkham, Innsmouth, "
               "Dunwich, Miskatonic, Necronomicon, Cthulhu, Nyarlathotep, Shub-Niggurath, Yog-Sothoth, Hastur, "
               "carniçal, Abissais, Usar Bibliotecas, Encontrar, Escutar, Esquivar, Lábia, Charme.")

# trilha sonora: climas (uma pasta cada em ferramentas/trilha/) e a reserva de quem estiver vazio
CLIMAS = ("calmo", "misterio", "investigacao", "tensao", "medo", "horror", "combate", "triste", "natureza", "cidade",
          "ritual", "biblioteca", "loucura", "mar", "revelacao")
RESERVA_TRILHA = {"combate": "tensao", "horror": "medo", "medo": "tensao", "tensao": "misterio",
                  "investigacao": "misterio", "ritual": "horror", "cidade": "calmo", "natureza": "calmo",
                  "triste": "calmo", "biblioteca": "investigacao", "loucura": "horror", "mar": "natureza",
                  "revelacao": "horror"}
CLIMA_INICIAL = "misterio"

# criação de personagem conversando com o Guardião
ESTILOS_CRIACAO = {
    "rapido": ("RÁPIDO, por perguntas, como nos RPGs de computador antigos que montam o personagem a partir de dilemas "
               "(estilo dos primeiros Elder Scrolls): faça de 8 a 10 perguntas curtas e situacionais, UMA por vez, cada uma "
               "com 3 ou 4 respostas numeradas (e a opção de responder com as próprias palavras). Das respostas, deduza a "
               "ocupação, a idade, onde ficam as características mais altas e as perícias. As características vêm dos "
               "dados (`py -3.12 ferramentas/rolar.py caracteristicas --jogador \"Nome\"`) ou do método do tiro rápido "
               "(40, 50, 50, 50, 60, 60, 70, 80, p. 48), à escolha do jogador. No fim mostre a ficha proposta, explique em "
               "poucas linhas por que cada escolha saiu assim e pergunte se o jogador quer trocar algo antes de salvar."),
    "detalhado": ("DETALHADO, passo a passo (p. 30-47): características (rolar, trocar de lugar ou 460 pontos, p. 47-48); "
                  "idade e seus modificadores; atributos derivados (PV, SAN, PM, MOV, Dano Extra, Corpo, Sorte); "
                  "ocupação, pontos ocupacionais e Nível de Crédito; interesses pessoais (INT×2); antecedentes e "
                  "conexão-chave; equipamento e dinheiro (Tabela II, p. 47). Em cada passo, ofereça várias opções com uma "
                  "frase sobre cada uma, explique as regras em palavras simples e deixe o jogador decidir. "
                  "Um passo por mensagem. Toda rolagem passa pelo rolar.py."),
}
CRIACAO_REGRAS = ("a ficha de investigador de Chamado de Cthulhu 7ª edição, pelas regras de criação do livro "
                  "(p. 30-47; quadro-resumo em regras/resumo.md; ocupações na p. 40-41; regras em regras/livro.txt)")
CRIACAO_CRONICA = "cidade, época (anos 1920 ou moderna), o mistério e o tom"
CRIACAO_LIVRE = "QUALQUER ocupação (as do livro ou uma criada com o Guardião, até oito perícias), idade ou origem"

# textos da página (interface.html: %%CHAVE%%)
TEXTOS = {
    "MESA": MESA,
    "TITULO": TITULO,
    "COR_TEMA": "#0e1211",
    "FONTES": "https://fonts.googleapis.com/css2?family=IM+Fell+English+SC&family=EB+Garamond:ital,wght@0,400;0,600;1,400&display=swap",
    "OPC1_DICA": "Se a ação pedir um teste e você falhar por pouco, gasta pontos de Sorte para passar (regra opcional, "
                 "p. 99). Não vale em Sorte, Sanidade, dano nem em teste forçado; a perícia não ganha marca. "
                 "Assim o Guardião não precisa perguntar.",
    "OPC1_ROTULO": "🍀 Gasto Sorte",
    "OPC1_CURTO": "🍀 Sorte",
    "OPC1_TITULO": "gasta Sorte se falhar por pouco",
    "OPC1_ICONE": "🍀",
    "OPC2_DICA": "Se a ação pedir um teste e você falhar, força o teste: uma segunda e última tentativa, com mais esforço, "
                 "e um risco pior se falhar de novo (p. 84). Combate, Sorte e Sanidade não se forçam.",
    "OPC2_ROTULO": "💪 Forço o teste",
    "OPC2_CURTO": "💪 forçar",
    "OPC2_TITULO": "força o teste se falhar",
    "OPC2_ICONE": "💪",
    "OPC2_LONGO": "se falhar",
    "ESCOLHA_LIVRE": "qualquer ocupação, idade ou origem",
    "ESCOLHA_LIVRE_LONGA": "qualquer ocupação do livro (ou uma criada com o Guardião) vale",
    "ETAPAS_CRIACAO": "características, idade, ocupação, perícias, antecedentes…",
    "EXEMPLO_IDEIA": "Ex.: um professor de antropologia da Miskatonic; uma jornalista que investiga desaparecimentos no porto; um médico que voltou da Grande Guerra…",
    "ILUSTRA_CLIMA": "no clima das gravuras dos livros de horror dos anos 1920",
    "DUVIDA_EXEMPLO": "como funciona um teste forçado, quando se perde Sanidade, o que faz o dano extra",
    "FIM_PERSONAGEM": FIM_PERSONAGEM,
}


# ================================================================ leitura da ficha (personagens/*.md)

def numero(txt):
    m = re.match(r"\s*\$?\s*(-?\d+)", txt or "")
    return int(m.group(1)) if m else None


def linhas_tabela(bloco):
    linhas = []
    for l in bloco.splitlines():
        l = l.strip()
        if not l.startswith("|"):
            continue
        celulas = [c.strip() for c in l.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) or c == "" for c in celulas):
            continue
        linhas.append(celulas)
    return linhas


def separar(md):
    """(topo, {título da seção: corpo}) de uma ficha em Markdown."""
    secoes = {}
    partes = re.split(r"^## +", md, flags=re.M)
    for p in partes[1:]:
        titulo, _, corpo = p.partition("\n")
        secoes[titulo.strip()] = corpo
    return partes[0], secoes


def cabecalho(topo):
    """As linhas "- Chave: valor   - Chave: valor" do topo da ficha, em pares [chave, valor]."""
    cab = []
    for l in topo.splitlines():
        if l.startswith("- "):
            for item in re.split(r"\s{2,}-\s+|\s+-\s+(?=[A-ZÀ-Ú][^:]{0,25}:)", l[2:]):
                k, _, v = item.partition(":")
                if k.strip():
                    cab.append([k.strip(), v.strip()])
    return cab


CARACTERISTICAS = ["FOR", "CON", "TAM", "DES", "APA", "INT", "POD", "EDU"]
NOMES_LONGOS = {"força": "FOR", "constituição": "CON", "tamanho": "TAM", "destreza": "DES", "aparência": "APA",
                "inteligência": "INT", "poder": "POD", "educação": "EDU"}


def ler_caracteristicas(bloco):
    """| FOR | 50 | 25 | 10 | (ou "Força") -> [{nome, valor}] na ordem da ficha oficial.
    Também aceita a linha "FOR 50 · CON 60 · ...". Metade e quinto são recalculados."""
    achadas = {}
    for l in linhas_tabela(bloco):
        nome = NOMES_LONGOS.get(l[0].lower(), l[0].upper())
        if nome in CARACTERISTICAS and len(l) > 1 and numero(l[1]) is not None:
            achadas[nome] = numero(l[1])
    if not achadas:
        for nome, v in re.findall(r"\b(FOR|CON|TAM|DES|APA|INT|POD|EDU)\s*:?\s*(\d+)", bloco):
            achadas[nome] = int(v)
    return [{"nome": n, "valor": achadas[n]} for n in CARACTERISTICAS if n in achadas]


def max_atual(texto, rotulo):
    """"Pontos de Vida máx.: 11   atual: 9" -> {"max": 11, "atual": 9} (atual vazio = igual ao máximo)."""
    m = re.search(rf"{rotulo}[^\n:]*?máx(?:imo|\.)?\s*:?\s*(\d+)(?:[^\n]*?atual\s*:?\s*(\d+))?", texto, re.I)
    if not m:
        return None
    mx = int(m.group(1))
    return {"max": mx, "atual": int(m.group(2)) if m.group(2) else mx}


def sim(texto, rotulo):
    m = re.search(rf"{rotulo}\s*:\s*([^\n-]*)", texto, re.I)
    return bool(m) and bool(re.match(r"\s*(sim|s\b|x\b|\[x\]|marcad)", m.group(1), re.I))


def ler_sanidade(texto):
    ini = re.search(r"Sanidade[^\n]*?inicial\s*:?\s*(\d+)", texto, re.I)
    mx = re.search(r"Sanidade[^\n]*?máx(?:ima|\.)?\s*:?\s*(\d+)", texto, re.I)
    at = re.search(r"Sanidade[^\n]*?atual\s*:?\s*(\d+)", texto, re.I)
    if not (ini or mx or at):
        return None
    inicial = int(ini.group(1)) if ini else None
    atual = int(at.group(1)) if at else (inicial or 0)
    return {"inicial": inicial if inicial is not None else atual, "max": int(mx.group(1)) if mx else 99, "atual": atual}


def valor_campo(texto, rotulo):
    m = re.search(rf"{rotulo}\s*:\s*([^\n]*?)(?:\s{{2,}}-|\s+-\s+[A-ZÀ-Ú]|$)", texto, re.I | re.M)
    return m.group(1).strip() if m else ""


def ler_pericias(bloco, caracs):
    """| Antropologia (01) | 12 | x | -> [{nome, base, valor, marcada}].
    "base" é o valor inicial da perícia (Esquivar = metade da DES; Língua Nativa = EDU): o painel esconde as que
    continuam na base."""
    c = {x["nome"]: x["valor"] for x in caracs}
    out = []
    for l in linhas_tabela(bloco)[1:]:
        if not l or not l[0] or len(l) < 2:
            continue
        m = re.match(r"(.+?)\s*\(([^()]*)\)\s*$", l[0])
        nome, base_txt = (m.group(1).strip(), m.group(2)) if m and re.search(r"\d|DES|EDU", m.group(2)) else (l[0], "")
        valor = numero(l[1])
        if valor is None:
            continue
        if "DES" in base_txt:
            base = c.get("DES", 0) // 2
        elif "EDU" in base_txt:
            base = c.get("EDU", 0)
        else:
            base = numero(base_txt) or 0
        marca = l[2].strip().lower() if len(l) > 2 else ""
        out.append({"nome": nome, "base": base, "valor": valor, "marcada": marca in ("x", "✓", "✔", "sim", "[x]"),
                    "sem_marca": marca in ("—", "-")})
    return out


def ler_armas(bloco):
    linhas = linhas_tabela(bloco)
    if not linhas:
        return []
    cab = linhas[0]
    return [dict(zip(cab, l)) for l in linhas[1:] if l and l[0]]


def ler_lista(bloco):
    """"- Chave: valor" -> [[chave, valor]] (só as preenchidas)."""
    out = []
    for l in bloco.splitlines():
        m = re.match(r"\s*-\s*([^:]+):\s*(.*)$", l)
        if m and m.group(2).strip():
            out.append([m.group(1).strip(), m.group(2).strip()])
    return out


def ler_ficha(md, arquivo=""):
    """Ficha em Markdown -> dados para o painel (sistema.js desenha). Sempre com "nome" e "cabecalho"."""
    topo, secoes = separar(md)

    def secao(prefixo):
        for t, c in secoes.items():
            if t.lower().startswith(prefixo.lower()):
                return c
        return ""

    nome = re.search(r"^#\s*(?:Ficha\s*[—-]\s*)?(.+)$", topo, re.M)
    caracs = ler_caracteristicas(secao("Características"))
    at = secao("Atributos")
    sorte = re.search(r"Sorte\s*:?\s*(\d+)", at)
    sorte_ini = re.search(r"Sorte[^\n]*?inicial\s*:?\s*(\d+)", at, re.I)

    extras = {}
    for t in ("Equipamento", "Notas"):
        c = secao(t).strip()
        if c:
            extras[t] = c

    return {
        "arquivo": arquivo,
        "nome": nome.group(1).strip() if nome else arquivo.rsplit(".", 1)[0],
        "cabecalho": cabecalho(topo),
        "caracteristicas": caracs,
        "pv": max_atual(at, "Pontos de Vida"),
        "lesao": sim(at, "Lesão grave"),
        "morrendo": sim(at, "Morrendo"),
        "inconsciente": sim(at, "Inconsciente"),
        "san": ler_sanidade(at),
        "insanidade": valor_campo(at, "Insanidade"),
        "sorte": {"atual": int(sorte.group(1)), "inicial": int(sorte_ini.group(1)) if sorte_ini else None} if sorte else None,
        "pm": max_atual(at, "Pontos de Magia"),
        "mov": valor_campo(at, "Movimento"),
        "dx": valor_campo(at, "Dano Extra"),
        "corpo": valor_campo(at, "Corpo"),
        "pericias": ler_pericias(secao("Perícias"), caracs),
        "armas": ler_armas(secao("Combate")),
        "antecedentes": ler_lista(secao("Antecedentes")),
        "financas": ler_lista(secao("Finanças").replace("   - ", "\n- ")),
        "extras": extras,
    }


def estado_ferimento(ficha):
    """Como o investigador está, em poucas palavras, para o painel de combate ("" se a ficha não diz)."""
    f = ficha or {}
    pv = f.get("pv")
    if not pv or pv["max"] <= 0:
        return ""
    if f.get("morrendo"):
        estado = "Morrendo"
    elif f.get("inconsciente") or pv["atual"] <= 0:
        estado = "Inconsciente"
    elif pv["atual"] >= pv["max"] and not f.get("lesao"):
        estado = "ileso"
    else:
        estado = ("Lesão grave · " if f.get("lesao") else "") + f"PV {pv['atual']}/{pv['max']}"
    louco = (f.get("insanidade") or "").strip()
    if louco and not re.match(r"(nenhuma|não|nao|-|—)$", louco, re.I):
        estado += " · insano"
    return estado
