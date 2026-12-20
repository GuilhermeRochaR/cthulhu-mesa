#!/usr/bin/env python3
"""
Rolador de dados para Chamado de Cthulhu, 7ª edição (edição brasileira).

Regras implementadas (páginas do livro, que batem com as páginas do PDF):
  - teste de perícia ou característica: 1D100 (um dado de dezena + um de unidade; 00 + 0 = 100) igual ou
    menor que o valor; dificuldade Regular (o valor), Difícil (metade) ou Extremo (um quinto), arredondando
    para baixo (p. 82-83)
  - níveis de sucesso: Regular, Sólido (metade), Extremo (um quinto), Crítico (01) (p. 89-91)
  - desastre: 100 sempre; 96-100 quando o número necessário para o sucesso é menor que 50 (p. 89-90)
  - dados de bônus e de penalidade: um dado de dezena a mais para cada; bônus fica com a menor dezena,
    penalidade com a maior; um anula o outro; no máximo 2 (p. 91-92, 114)
  - teste forçado: segunda e última tentativa, com consequência pior se falhar (p. 84-86)
  - teste de Sanidade: 1D100 contra a SAN atual, sem dados de bônus ou penalidade; perda "sucesso/fracasso";
    desastre = perda máxima; 5+ de uma vez = teste de INT (insanidade temporária); 1/5 da SAN num dia =
    insanidade indefinida (p. 154-156)
  - dano: a jogada da arma + dano extra (DX); sucesso Extremo = dano máximo; empalamento = máximo + uma
    jogada da arma (p. 103-104)
  - melhoria de perícia (fase de desenvolvimento) e da Sorte: 1D100 maior que o valor, ou acima de 95,
    ganha 1D10 (p. 94, 99)
  - características do investigador: FOR, CON, DES, APA, POD e Sorte 3D6x5; TAM, INT, EDU (2D6+6)x5 (p. 30-32)

Uso:
  python ferramentas/rolar.py teste VALOR [--dificuldade regular|dificil|extremo] [--bonus N] [--penalidade N]
                                          [--forcado] [--motivo "texto"]
  python ferramentas/rolar.py sanidade SAN PERDA [--hoje N] [--motivo "texto"]     (PERDA: "0/1D6", "1/1D4+1")
  python ferramentas/rolar.py dano ARMA [--dx DX] [--extremo | --empala] [--motivo "texto"]
  python ferramentas/rolar.py melhoria VALOR [--motivo "Perícia"]
  python ferramentas/rolar.py rolar EXPR [--vezes N] [--motivo "texto"]           (EXPR: "1D10", "2D6+6", "1D100")
  python ferramentas/rolar.py caracteristicas [--motivo "Nome"]
  (todos aceitam --para "Nome": no modo grupo, só esse jogador vê a rolagem)
  (todos aceitam --jogador "Nome": a rolagem é do investigador desse jogador, e na interface é ele
   quem toca no botão para rolar; sem --jogador, é rolagem de PNJ e os dados rolam sozinhos)

Exemplos:
  python ferramentas/rolar.py teste 55 --dificuldade dificil --jogador "Harvey" --motivo "Usar Bibliotecas de Harvey"
  python ferramentas/rolar.py teste 25 --penalidade 1 --jogador "Harvey" --motivo "Lutar (Briga): empurrar o bandido"
  python ferramentas/rolar.py sanidade 45 0/1D6 --jogador "Harvey" --motivo "ver um carniçal"
  python ferramentas/rolar.py dano 1D4 --dx 1D4 --empala --motivo "canivete do bandido"
"""
import argparse
import datetime
import os
import pathlib
import re
import secrets
import sys

RAIZ = pathlib.Path(os.environ.get("MESA_DADOS") or pathlib.Path(__file__).resolve().parent.parent)   # dados da mesa (MESA_DADOS: perfil do menu)
LOG = RAIZ / "campanha" / "rolagens.log"

_rng = secrets.SystemRandom()

DIFICULDADES = {"regular": (1, "Regular"), "dificil": (2, "Difícil"), "extremo": (3, "Extremo")}
NIVEIS = {4: "CRÍTICO", 3: "EXTREMO", 2: "SÓLIDO", 1: "REGULAR"}
NOME_NIVEL = {4: "Crítico", 3: "Extremo", 2: "Sólido", 1: "Regular"}


def dado(lados, n=1):
    """n dados de `lados` faces (1..lados)."""
    return [_rng.randint(1, lados) for _ in range(n)]


def registrar(linha):
    try:
        LOG.parent.mkdir(parents=True, exist_ok=True)
        carimbo = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with LOG.open("a", encoding="utf-8") as f:
            f.write(f"[{carimbo}] {linha}\n")
    except OSError:
        pass  # o log é conveniência; a rolagem continua valendo


def erro(msg):
    print(f"Erro: {msg}", file=sys.stderr)
    raise SystemExit(2)


# ---------------------------------------------------------------- 1D100

def percentil(extra=0):
    """1D100 com `extra` dados de bônus (>0) ou de penalidade (<0).
    -> (dezenas [0..90], unidade [0..9], resultado 1..100)"""
    unidade = dado(10)[0] % 10
    dezenas = [(v % 10) * 10 for v in dado(10, 1 + abs(extra))]
    candidatos = [(t + unidade) or 100 for t in dezenas]
    if extra > 0:
        res = min(candidatos)
    elif extra < 0:
        res = max(candidatos)
    else:
        res = candidatos[0]
    return dezenas, unidade, res


def nivel(res, valor):
    """O nível de sucesso alcançado: 4 crítico, 3 extremo, 2 sólido, 1 regular, 0 fracasso."""
    if res == 1:
        return 4
    if res <= valor // 5:
        return 3
    if res <= valor // 2:
        return 2
    if res <= valor:
        return 1
    return 0


def desastre(res, limite, alcancado, exigido):
    """100 é sempre desastre; 96-99 também, se o número necessário for menor que 50 e o teste falhou."""
    if res == 100:
        return True
    return res >= 96 and limite < 50 and alcancado < exigido


def limite_de(valor, exigido):
    return {1: valor, 2: valor // 2, 3: valor // 5}[exigido]


def texto_extra(extra):
    if not extra:
        return ""
    n = abs(extra)
    return f"{n} dado{'s' if n > 1 else ''} de {'bônus' if extra > 0 else 'penalidade'}"


def linhas_percentil(dezenas, unidade, res, extra):
    escolha = "" if not extra else (" (fica a menor dezena)" if extra > 0 else " (fica a maior dezena)")
    return [f"Dezenas: {dezenas}", f"Unidade: {unidade}", f"Resultado: {res}{escolha}"]


def teste(valor, dificuldade="regular", bonus=0, penalidade=0):
    """-> (texto, resultado, cabeçalho sem o motivo). Desastre e crítico valem sempre."""
    if valor < 0:
        erro("o valor da perícia ou característica não pode ser negativo")
    if dificuldade not in DIFICULDADES:
        erro("dificuldade deve ser regular, dificil ou extremo")
    extra = bonus - penalidade
    aviso = ""
    if abs(extra) > 2:
        aviso = (f"Aviso: no máximo 2 dados de {'bônus' if extra > 0 else 'penalidade'} (p. 91); "
                 "o excesso, numa arma de fogo, sobe a dificuldade (p. 114)")
        extra = 2 if extra > 0 else -2
    exigido, nome_dif = DIFICULDADES[dificuldade]
    limite = limite_de(valor, exigido)
    dezenas, unidade, res = percentil(extra)
    alc = nivel(res, valor)
    linhas = linhas_percentil(dezenas, unidade, res, extra)
    linhas.append(f"Níveis: Regular {valor} · Sólido {valor // 2} · Extremo {valor // 5}")
    if aviso:
        linhas.append(aviso)
    if desastre(res, limite, alc, exigido):
        final = "DESASTRE"
    elif alc >= exigido:
        final = f"SUCESSO {NIVEIS[alc]}"
    elif alc > 0:
        final = f"FRACASSO (alcançou {NOME_NIVEL[alc]}, precisava {nome_dif})"
    else:
        final = "FRACASSO"
    linhas.append(f"=> {final}")
    cab = f"{valor}% · {nome_dif} ({limite} ou menos)" + (f" · {texto_extra(extra)}" if extra else "")
    return "\n".join(linhas), final, cab


# ---------------------------------------------------------------- expressões de dados ("1D6+1", "2D10+1")

TERMO = r"(\d*D\d+|\d+)"


def termos(expr):
    e = (expr or "").replace(" ", "").upper()
    if not re.fullmatch(rf"[+-]?{TERMO}([+-]{TERMO})*", e):
        erro(f"expressão de dados inválida: {expr!r} (use algo como 1D6, 1D4+1, 2D6+6, 1D10/1D100)")
    out = []
    for sinal, corpo in re.findall(rf"([+-]?){TERMO}", e):
        s = -1 if sinal == "-" else 1
        if "D" in corpo:
            n, lados = corpo.split("D")
            n, lados = int(n or 1), int(lados)
            if not (1 <= n <= 100 and 2 <= lados <= 100):
                erro(f"dados fora do razoável: {corpo}")
            out.append((s, n, lados))
        else:
            out.append((s, int(corpo), 0))
    return out


def maximo(expr):
    return sum(s * (n * lados if lados else n) for s, n, lados in termos(expr))


def jogar(expr, rotulo=""):
    """-> (total, linhas "1D6: [4]") para cada termo com dados."""
    total, linhas = 0, []
    for s, n, lados in termos(expr):
        if not lados:
            total += s * n
            continue
        v = dado(lados, n)
        total += s * sum(v)
        linhas.append(f"{'-' if s < 0 else ''}{n}D{lados}{f' ({rotulo})' if rotulo else ''}: {v}")
    return total, linhas


def fixo(expr):
    return sum(s * n for s, n, lados in termos(expr) if not lados)


# ---------------------------------------------------------------- Sanidade

def sanidade(san, perda, hoje=0):
    if not 0 <= san <= 99:
        erro("a SAN atual vai de 0 a 99")
    if "/" not in perda:
        erro('a perda é "sucesso/fracasso", por exemplo 0/1D6 ou 1/1D4+1')
    p_suc, p_fra = [x.strip() for x in perda.split("/", 1)]
    termos(p_suc), termos(p_fra)
    dezenas, unidade, res = percentil(0)
    alc = nivel(res, san)
    linhas = linhas_percentil(dezenas, unidade, res, 0)
    if desastre(res, san, alc, 1):
        estado, expr = "DESASTRE", p_fra
        perdido = maximo(p_fra)
        linhas += [f"=> {estado}", f"Perda máxima: {p_fra} = {perdido}"]
    else:
        estado, expr = ("SUCESSO" if alc else "FRACASSO"), (p_suc if alc else p_fra)
        perdido, det = jogar(expr)
        linhas += [f"=> {estado}"] + [f"Perda {l}" for l in det]
        if not det and perdido:
            linhas.append(f"Perda fixa: {perdido}")
    perdido = max(0, perdido)
    nova = max(0, san - perdido)
    if perdido:
        linhas.append(f"=> PERDE {perdido} de Sanidade (SAN {san} → {nova})")
    else:
        linhas.append("=> NÃO PERDE Sanidade")
    if estado != "SUCESSO":
        linhas.append("Aviso: fracassou no teste — o investigador perde o controle por um instante (p. 154)")
    if perdido >= 5:
        linhas.append("Aviso: perdeu 5 ou mais de uma vez — teste de INT: se PASSAR, insanidade temporária "
                      "por 1D10 horas; se falhar, a mente reprime a lembrança (p. 155-156)")
    inicio = san + hoje
    if perdido and inicio and hoje + perdido >= max(1, inicio // 5):
        linhas.append(f"Aviso: perdeu {hoje + perdido} hoje, um quinto ou mais da SAN do começo do dia "
                      f"({inicio}) — insanidade indefinida (p. 156)")
    elif perdido:
        linhas.append(f"Um quinto da SAN do começo do dia: {max(1, inicio // 5)} (somando o dia: {hoje + perdido})")
    if nova == 0:
        linhas.append("Aviso: SAN zero — insanidade permanente; o investigador sai de jogo (p. 156)")
    return "\n".join(linhas), f"{estado}; perde {perdido}", f"SAN {san} · perda {p_suc}/{p_fra}"


# ---------------------------------------------------------------- dano

def dano(arma, dx="", extremo=False, empala=False):
    termos(arma)
    if dx:
        termos(dx)
    linhas = []
    if extremo or empala:
        m_arma, m_dx = maximo(arma), (maximo(dx) if dx else 0)
        linhas.append(f"Máximo: {arma} = {m_arma}" + (f" · dano extra {dx} = {m_dx}" if dx else ""))
        total = m_arma + m_dx
        if empala:
            v, det = jogar(arma)
            linhas += det
            total += v
    else:
        total, det = jogar(arma)
        linhas += det
        if dx:
            v, det = jogar(dx, "dano extra")
            linhas += det
            total += v
    total = max(0, total)
    linhas.append(f"=> Dano: {total}")
    tipo = " (empalamento: máximo + nova jogada da arma)" if empala else " (Extremo: dano máximo)" if extremo else ""
    return "\n".join(linhas), f"Dano {total}", f"{arma}{('+' + dx) if dx else ''}{tipo}"


# ---------------------------------------------------------------- melhoria, características, rolagem livre

def melhoria(valor):
    dezenas, unidade, res = percentil(0)
    linhas = linhas_percentil(dezenas, unidade, res, 0)
    if res > valor or res > 95:
        ganho = dado(10)[0]
        novo = valor + ganho
        linhas += [f"1D10: [{ganho}]", f"=> MELHOROU +{ganho} ({valor} → {novo})"]
        if valor < 90 <= novo:
            linhas.append("Aviso: chegou a 90 ou mais — ganha 2D6 de Sanidade (p. 94)")
        return "\n".join(linhas), f"melhorou +{ganho}", f"{valor}%"
    linhas.append("=> NÃO MELHOROU")
    return "\n".join(linhas), "não melhorou", f"{valor}%"


CARACTERISTICAS = [("FOR", "3D6", 0), ("CON", "3D6", 0), ("DES", "3D6", 0), ("APA", "3D6", 0), ("POD", "3D6", 0),
                   ("TAM", "2D6", 6), ("INT", "2D6", 6), ("EDU", "2D6", 6), ("Sorte", "3D6", 0)]


def caracteristicas():
    linhas, valores = [], []
    for nome, expr, soma in CARACTERISTICAS:
        n, lados = (int(x) for x in expr.split("D"))
        v = dado(lados, n)
        total = (sum(v) + soma) * 5
        linhas.append(f"{nome} {expr}: {v}{f' +{soma}' if soma else ''} ×5 = {total}")
        valores.append(f"{nome} {total}")
    linhas.append("=> " + " · ".join(valores))
    return "\n".join(linhas), " · ".join(valores), "FOR, CON, DES, APA, POD e Sorte 3D6×5; TAM, INT, EDU (2D6+6)×5"


def rolar_livre(expr, vezes=1):
    total, det = jogar(expr)
    if not det and "D" not in expr.upper():
        erro("a expressão não tem dados")
    final = total * vezes
    linhas = det + [f"=> {final}" + (f" ({total} ×{vezes})" if vezes != 1 else "")]
    return "\n".join(linhas), str(final), expr.upper().replace(" ", "") + (f" ×{vezes}" if vezes != 1 else "")


# ---------------------------------------------------------------- linha de comando

def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    p = argparse.ArgumentParser(description="Dados de Chamado de Cthulhu 7ª ed.")
    sub = p.add_subparsers(dest="modo", required=True)

    comum = argparse.ArgumentParser(add_help=False)
    comum.add_argument("--para", default="", help="modo grupo: rolagem privada deste jogador")
    comum.add_argument("--jogador", default="", help="rolagem do investigador deste jogador (não de PNJ)")
    comum.add_argument("--motivo", default="")

    t = sub.add_parser("teste", help="teste de perícia ou característica (1D100)", parents=[comum])
    t.add_argument("valor", type=int)
    t.add_argument("--dificuldade", "--dif", default="regular",
                   type=lambda s: s.lower().replace("í", "i"), help="regular, dificil ou extremo")
    t.add_argument("--bonus", type=int, default=0, help="dados de bônus (até 2)")
    t.add_argument("--penalidade", type=int, default=0, help="dados de penalidade (até 2)")
    t.add_argument("--forcado", action="store_true", help="teste forçado (segunda e última tentativa)")

    s = sub.add_parser("sanidade", help="teste de Sanidade e perda", parents=[comum])
    s.add_argument("san", type=int)
    s.add_argument("perda", help='"sucesso/fracasso", por exemplo 0/1D6')
    s.add_argument("--hoje", type=int, default=0, help="SAN já perdida hoje (regra da insanidade indefinida)")

    d = sub.add_parser("dano", help="dano de um ataque", parents=[comum])
    d.add_argument("arma", help="dano da arma, por exemplo 1D8 ou 1D10+2")
    d.add_argument("--dx", default="", help="dano extra do atacante (não vale em armas de fogo)")
    g = d.add_mutually_exclusive_group()
    g.add_argument("--extremo", action="store_true", help="sucesso Extremo com arma que não empala: dano máximo")
    g.add_argument("--empala", action="store_true", help="sucesso Extremo com arma que empala")

    m = sub.add_parser("melhoria", help="fase de desenvolvimento: perícia marcada ou Sorte", parents=[comum])
    m.add_argument("valor", type=int)

    sub.add_parser("caracteristicas", help="as características de um investigador novo", parents=[comum])

    r = sub.add_parser("rolar", help="rolagem livre, por exemplo 1D10 ou 1D100", parents=[comum])
    r.add_argument("expr")
    r.add_argument("--vezes", type=int, default=1)

    a = p.parse_args()
    motivo = f" — {a.motivo}" if a.motivo else ""

    if a.modo == "teste":
        txt, res, cab = teste(a.valor, a.dificuldade, a.bonus, a.penalidade)
        cab = ("TESTE FORÇADO " if a.forcado else "TESTE ") + cab
    elif a.modo == "sanidade":
        txt, res, cab = sanidade(a.san, a.perda, a.hoje)
        cab = "TESTE DE SANIDADE " + cab
    elif a.modo == "dano":
        txt, res, cab = dano(a.arma, a.dx, a.extremo, a.empala)
        cab = "DANO " + cab
    elif a.modo == "melhoria":
        txt, res, cab = melhoria(a.valor)
        cab = "MELHORIA " + cab
    elif a.modo == "caracteristicas":
        txt, res, cab = caracteristicas()
        cab = "CARACTERÍSTICAS " + cab
    else:
        txt, res, cab = rolar_livre(a.expr, a.vezes)
        cab = "ROLAGEM " + cab

    print(f"{cab}{motivo}\n{txt}")
    registrar(f"{cab}{motivo} | {res}")


if __name__ == "__main__":
    main()
