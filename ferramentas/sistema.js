/* O que a interface tem de próprio do SISTEMA DE JOGO: Chamado de Cthulhu, 7ª edição (edição brasileira).
   O motor (interface.html) chama estas funções; cada mesa (Vampiro, Lobisomem, Cthulhu) tem o seu sistema.js.
     cenaTopo(cena)            a frase da cena no topo (quando · local · clima)
     fichaHtml(f, cena)        a ficha no painel (f vem de sistema.py: ler_ficha)
     hudPartes(f)              os vitais resumidos no alto da cena (celular)
     lerRolagens(texto)        a saída do rolar.py -> rolagens
     NOMES_ROL, infoRolagem(r), pecasRolagem(r), classeDado(r, v, extra), rotuloFace(r, v, extra),
     faceAleatoria(r, v, extra), resultadoRolagem(r)   como cada rolagem aparece e cai na mesa
   Ajudantes do motor que pode usar: esc, attr, D (explicação do glossário), pontos, caixas, semPag, grupoHtml, etiquetas.
   Nos dados, "v" de cada peça é um objeto { k: "pct" | "uni" | "d", n, lados, fora }: dezena, unidade ou outro dado. */

const SISTEMA = {
  mesa: "Mesa de Cthulhu",
  campoTempo: "Data e hora no jogo",
  rotuloTempo: "Quando",
  opcao1Solo: "se falhar por pouco, gasto Sorte",
  opcao2Solo: "se falhar, forço o teste",
  ocultarRotulo: "ocultar as que estão na base",
};

const metade = v => Math.floor((+v || 0) / 2);
const quinto = v => Math.floor((+v || 0) / 5);
const nadaDeInsanidade = t => !t || /^(nenhuma|não|nao|-|—|sã|são)\b/i.test(t.trim());
const nomeBase = n => (n || "").replace(/\s*\(.*\)\s*$/, "").trim();      // "Arte/Ofício (Fotografia)" -> "Arte/Ofício"

/* ---------------- cena ---------------- */
function cenaTopo(cena) {
  return [cena[SISTEMA.campoTempo], cena["Local"], cena["Clima e luz"]]
    .filter(Boolean).map(s => s.split(";")[0]).join(" · ");
}

/* ---------------- ficha ---------------- */
function barra(atual, max, classe) {
  const pct = max > 0 ? Math.max(0, Math.min(100, Math.round(100 * atual / max))) : 0;
  return `<div class="barra ${classe}"><span style="width:${pct}%"></span></div>`;
}
function caixasPV(pv) {
  if (!pv) return "";
  const total = Math.max(pv.max, pv.atual);
  if (total > 30) return barra(pv.atual, pv.max, "pv");
  return `<div class="caixas">${Array.from({ length: total }, (_, i) =>
    `<span class="cx pv ${i < pv.atual ? "cheia" : ""}"></span>`).join("")}</div>`;
}
function valorPericia(f, nome) {
  const alvo = nomeBase(nome).toLowerCase();
  const p = (f.pericias || []).find(x => x.nome.toLowerCase() === (nome || "").toLowerCase())
    || (f.pericias || []).find(x => nomeBase(x.nome).toLowerCase() === alvo);
  return p ? p.valor : null;
}

/* arma: como se usa (o teste, o dano, alcance e defeito) */
function dicaArma(a, pericia, v) {
  const linhas = [];
  if (pericia) linhas.push(`Ataque: d100 em ${pericia}${v != null ? ` (${v}%)` : ""}: igual ou menor acerta. ${
    v != null ? `Difícil: ${Math.floor(v / 2)}% ou menos; Extremo: ${Math.floor(v / 5)}% ou menos, dano máximo (lâmina ou bala empala: máximo + mais uma jogada).` : ""}`);
  if (a["Dano"]) linhas.push(`Dano ${a["Dano"]}${/DX|\+\s*DB/i.test(a["Dano"]) ? " (DX = Dano Extra: força e tamanho, só no corpo a corpo)" : ""}.`);
  if (a["Alcance"] && a["Alcance"] !== "toque") linhas.push(`Alcance ${a["Alcance"]}: até ele, normal; até o dobro, Difícil; até o quádruplo, Extremo.`);
  if (a["Defeito"] && a["Defeito"] !== "—") linhas.push(`Defeito ${a["Defeito"]}: tirou esse número ou mais, a arma não dispara (trava ou falha) (p. 118).`);
  return linhas.join("\n");
}

function fichaHtml(f, cena) {
  const cab = Object.fromEntries(f.cabecalho);
  const c = Object.fromEntries((f.caracteristicas || []).map(x => [x.nome, x.valor]));
  const san = f.san, pv = f.pv, pm = f.pm, sorte = f.sorte;
  const insano = !nadaDeInsanidade(f.insanidade);
  const estados = [
    f.morrendo && `<span class="estado grave"${D("Morrendo")}>Morrendo</span>`,
    f.inconsciente && !f.morrendo && `<span class="estado"${D("Inconsciente")}>Inconsciente</span>`,
    f.lesao && `<span class="estado"${D("Lesão grave")}>Lesão grave</span>`,
    insano && `<span class="estado loucura"${D("Insanidade")}>Insanidade: ${esc(f.insanidade)}</span>`,
  ].filter(Boolean);
  const pericias = (f.pericias || []).slice().sort((a, b) => a.nome.localeCompare(b.nome, "pt"));
  return `
    <h2>${esc(f.nome)}</h2>
    <div class="sub">${[
      cab["Ocupação"] && `<span${D(semPag(cab["Ocupação"])) || D("Ocupação")}>${esc(cab["Ocupação"])}</span>`,
      cab["Idade"] && `${esc(cab["Idade"])} anos`.replace(/anos anos/, "anos"),
      cab["Era"] && `<span${D("Era")}>${esc(cab["Era"])}</span>`].filter(Boolean).join(" · ")}</div>
    ${cab["Residência"] ? `<div class="sub">${esc(cab["Residência"])}${cab["Nascimento"] ? ` · nasceu em ${esc(cab["Nascimento"])}` : ""}</div>` : ""}

    <div class="bloco"><h3>Cena</h3><div class="cena-card">
      ${cena[SISTEMA.campoTempo] ? `<div><b>${SISTEMA.rotuloTempo}:</b> ${esc(cena[SISTEMA.campoTempo])}</div>` : ""}
      ${cena["Local"] ? `<div><b>Local:</b> ${esc(cena["Local"])}</div>` : ""}
      ${cena["Clima e luz"] ? `<div><b>Clima e luz:</b> ${esc(cena["Clima e luz"])}</div>` : ""}
    </div></div>

    <div class="bloco"><h3>Vitais</h3>
      ${estados.length ? `<div class="estados">${estados.join("")}</div>` : ""}
      ${pv ? `<div class="vital" data-k="pv" data-v="${pv.atual}/${pv.max}"${D("Pontos de Vida")}><div class="trilha"><span class="rot">Pontos de Vida</span>
        <span class="num">${pv.atual} de ${pv.max}</span></div>${caixasPV(pv)}
        <div class="limiar"${D("Lesão grave")}>Lesão grave: ${Math.ceil(pv.max / 2)}+ de dano num golpe só</div></div>` : ""}
      ${san ? `<div class="vital" data-k="san" data-v="${san.atual}/${san.max}"${D("Sanidade")}><div class="trilha"><span class="rot">Sanidade</span>
        <span class="num">${san.atual} <small>(máx. ${san.max}${san.inicial != null ? ` · inicial ${san.inicial}` : ""})</small></span></div>
        ${barra(san.atual, 99, "san")}
        <div class="limiar"${D("Insanidade")}>Perder 5+ de uma vez: teste de INT · perder ${Math.max(1, quinto(san.atual))}+ num dia: insanidade indefinida</div></div>` : ""}
      ${sorte ? `<div class="vital" data-k="sorte" data-v="${sorte.atual}"${D("Sorte")}><div class="trilha"><span class="rot">Sorte</span>
        <span class="num">${sorte.atual}</span></div>${barra(sorte.atual, 99, "sorte")}</div>` : ""}
      ${pm ? `<div class="vital" data-k="pm" data-v="${pm.atual}/${pm.max}"${D("Pontos de Magia")}><div class="trilha"><span class="rot">Pontos de Magia</span>
        <span class="num">${pm.atual} de ${pm.max}</span></div>${pm.max <= 30 ? caixas(pm.atual, Math.max(pm.max, pm.atual), "pm") : barra(pm.atual, pm.max, "pm")}</div>` : ""}
      <div class="derivados">${[
        f.mov && `<span${D("Movimento")}>MOV <b>${esc(f.mov)}</b></span>`,
        f.dx && `<span${D("Dano Extra")}>Dano Extra <b>${esc(f.dx)}</b></span>`,
        f.corpo && `<span${D("Corpo")}>Corpo <b>${esc(f.corpo)}</b></span>`].filter(Boolean).join("")}</div>
    </div>

    ${(f.caracteristicas || []).length ? `<div class="bloco"><h3${D("Características")}>Características</h3>
      <div class="caracs">${f.caracteristicas.map(x => `<div class="caracq" data-k="c:${x.nome}" data-v="${x.valor}"${D(x.nome)}>
        <span class="n">${esc(x.nome)}</span><b>${x.valor}</b><small>${metade(x.valor)} · ${quinto(x.valor)}</small></div>`).join("")}</div>
      <div class="dica-frac">valor · metade (Difícil) · um quinto (Extremo)</div></div>` : ""}

    <div class="bloco ${ocultarZeros ? "oculta-zero" : ""}" id="blocoHab"><h3>Perícias
      <span class="alternar" id="altZeros">${ocultarZeros ? "mostrar todas" : SISTEMA.ocultarRotulo}</span></h3>
      <div class="pericias">${pericias.map(p => `<div class="carac pericia ${p.valor > p.base ? "" : "zero"} ${p.marcada ? "marcada" : ""}"
        data-k="p:${attr(p.nome)}" data-v="${p.valor}${p.marcada ? "x" : ""}"${D(nomeBase(p.nome), p.nome !== nomeBase(p.nome) ? p.nome : "")}>
        <span class="n">${p.marcada ? `<i class="marca" title="marcada: tenta melhorar na fase de desenvolvimento">✓</i>` : ""}${esc(p.nome)}</span>
        <span class="pv3"><b>${p.valor}</b><small>${metade(p.valor)}/${quinto(p.valor)}</small></span></div>`).join("")}</div>
      ${pericias.some(p => p.marcada) ? `<div class="dica-frac"><i class="marca">✓</i> marcada: na fase de desenvolvimento, rola para melhorar</div>` : ""}
    </div>

    ${(f.armas || []).length ? `<div class="bloco"><h3${D("Combate")}>Combate</h3>${f.armas.map(a => {
      const pericia = a["Perícia"] || "";
      const v = valorPericia(f, pericia);
      return `<div class="arma" data-k="arma:${attr(a["Arma"] || "")}" data-v="${attr(Object.values(a).join("|"))}">
        <div><b${D(a["Arma"] || "", dicaArma(a, pericia, v))}>${esc(a["Arma"] || "")}</b>${pericia ? ` <span class="suave"${D(nomeBase(pericia))}>${esc(pericia)}${v != null ? ` ${v}%` : ""}</span>` : ""}</div>
        <div class="suave">${[a["Dano"] && `dano ${esc(a["Dano"])}`, a["Alcance"] && a["Alcance"] !== "toque" && esc(a["Alcance"]),
          a["Ataques"] && a["Ataques"] !== "1" && `${esc(a["Ataques"])} por rodada`, a["Munição"] && a["Munição"] !== "—" && `munição ${esc(a["Munição"])}`,
          a["Defeito"] && a["Defeito"] !== "—" && `defeito ${esc(a["Defeito"])}`].filter(Boolean).join(" · ")}</div></div>`;
    }).join("")}${c.DES ? `<div class="dica-frac"${D("Esquivar")}>Esquivar ${valorPericia(f, "Esquivar") ?? metade(c.DES)}% · ordem de ação: DES ${c.DES} (arma de fogo pronta: ${c.DES + 50})</div>` : ""}</div>` : ""}

    ${(f.antecedentes || []).length ? `<div class="bloco"><h3${D("Antecedentes")}>Antecedentes</h3>${f.antecedentes.map(([k, v]) =>
      `<div class="vant" data-k="ant:${attr(k)}" data-v="${attr(v)}"><span class="k"${D(k === "Características" ? "Traços" : k)}>${esc(k)}</span>${esc(v)}</div>`).join("")}</div>` : ""}

    ${(f.financas || []).length ? `<div class="bloco"><h3${D("Nível de Crédito")}>Finanças</h3><div class="derivados">${f.financas.map(([k, v]) =>
      `<span${D(k)}>${esc(k)} <b>${esc(v)}</b></span>`).join("")}</div></div>` : ""}

    ${Object.entries(f.extras || {}).map(([k, v]) => `<div class="bloco"><details><summary${D(k)}>${esc(k)}</summary><div class="txt">${esc(v)}</div></details></div>`).join("")}
  `;
}

/* vitais resumidos no alto da cena (celular): [classe, html, valor que, se mudar, pisca] */
function hudPartes(f) {
  const pv = f.pv, san = f.san;
  return [
    pv && ["h-pv" + (pv.atual < pv.max ? " h-ferido" : ""), `PV <b>${pv.atual}</b>/${pv.max}`, pv.atual],
    san && ["h-san", `SAN <b>${san.atual}</b>`, san.atual],
    f.sorte && ["h-sorte", `Sorte <b>${f.sorte.atual}</b>`, f.sorte.atual],
    f.pm && ["h-pm", `PM <b>${f.pm.atual}</b>`, f.pm.atual],
    f.morrendo ? ["h-estado h-ferido", "<b>Morrendo</b>", "morrendo"] : f.lesao && ["h-estado h-ferido", "<b>Lesão grave</b>", "lesao"],
    !nadaDeInsanidade(f.insanidade) && ["h-estado h-loucura", "<b>Insano</b>", f.insanidade],
  ];
}

/* ---------------- dados: lê a saída do rolar.py e mostra d100 (dezena + unidade) e os outros dados ---------------- */
const CAB_ROL = /^(TESTE FORÇADO|TESTE DE SANIDADE|TESTE|MELHORIA|DANO|ROLAGEM|CARACTERÍSTICAS)\b\s*(.*)$/;
const TIPO_ROL = { "TESTE FORÇADO": "FORÇADO", "TESTE DE SANIDADE": "SANIDADE", "CARACTERÍSTICAS": "CARAC" };
const listaDados = s => JSON.parse(s);

function lerRolagens(texto) {
  const rols = []; let r = null;
  for (const bruta of texto.replace(/\r/g, "").split("\n")) {
    const l = bruta.trim().replace(/^🎲\s*/, ""); let m;
    if ((m = l.match(CAB_ROL))) {
      const partes = m[2].split(/\s+—\s+/);
      const cab = partes[0] || "", motivo = partes.slice(1).join(" — ");
      r = { tipo: TIPO_ROL[m[1]] || m[1], cab: cab.trim(), motivo: motivo.trim(), dezenas: [], unidade: null, resultado: null,
            grupos: [], res: "", perda: "", avisos: [], maximo: "", total: null, extra: 0, valor: null, dif: "Regular", limite: null };
      let x;
      if ((x = cab.match(/(\d+)%/))) r.valor = +x[1];
      if ((x = cab.match(/SAN (\d+)/))) r.valor = +x[1];
      if ((x = cab.match(/(Regular|Difícil|Extremo) \((\d+) ou menos\)/))) { r.dif = x[1]; r.limite = +x[2]; }
      if ((x = cab.match(/(\d) dados? de (bônus|penalidade)/))) r.extra = x[2] === "bônus" ? +x[1] : -x[1];
      if ((x = cab.match(/perda (\S+)/))) r.perdaExpr = x[1];
      rols.push(r); continue;
    }
    if (!r) continue;
    if ((m = l.match(/^Dezenas:\s*(\[[\d,\s]*\])/))) r.dezenas = listaDados(m[1]);
    else if ((m = l.match(/^Unidade:\s*(\d)/))) r.unidade = +m[1];
    else if ((m = l.match(/^Resultado:\s*(\d+)/))) r.resultado = +m[1];
    else if ((m = l.match(/^(FOR|CON|DES|APA|POD|TAM|INT|EDU|Sorte) (\d+)D(\d+): (\[[\d,\s]*\])( \+\d+)? ×5 = (\d+)$/)))
      r.grupos.push({ rot: m[1], lados: +m[3], vals: listaDados(m[4]), soma: (m[5] || "").trim(), total: +m[6] });
    else if ((m = l.match(/^(Perda )?(-?)(\d+)D(\d+)(?:\s*\(([^)]*)\))?:\s*(\[[\d,\s]*\])$/)))
      r.grupos.push({ rot: m[1] ? "perda" : (m[5] || ""), lados: +m[4], vals: listaDados(m[6]), qtd: +m[3] });
    else if ((m = l.match(/^Perda (máxima|fixa):\s*(.*)$/))) r.maximo = m[2];
    else if ((m = l.match(/^Máximo:\s*(.*)$/))) r.maximo = m[1];
    else if ((m = l.match(/^Aviso:\s*(.*)$/))) r.avisos.push(m[1]);
    else if ((m = l.match(/^=>\s*((?:PERDE|NÃO PERDE).*)$/))) r.perda = m[1];
    else if ((m = l.match(/^=>\s*Dano:\s*(\d+)/))) { r.total = +m[1]; r.res = l.slice(3); }
    else if ((m = l.match(/^=>\s*(.*)$/))) { if (!r.res) r.res = m[1]; }
  }
  return rols.filter(x => x.res || x.dezenas.length || x.grupos.length);
}

const NOMES_ROL = { TESTE: "Teste", "FORÇADO": "Teste forçado", SANIDADE: "Teste de Sanidade", MELHORIA: "Melhoria",
  DANO: "Dano", ROLAGEM: "Rolagem", CARAC: "Características" };

function infoRolagem(r) {
  const extra = r.extra ? `${Math.abs(r.extra)} dado${Math.abs(r.extra) > 1 ? "s" : ""} de ${r.extra > 0 ? "bônus (fica a menor dezena)" : "penalidade (fica a maior dezena)"}` : "";
  if (r.tipo === "TESTE" || r.tipo === "FORÇADO")
    return [r.valor != null && `${r.valor}%`, r.limite != null && `${r.dif}: ${r.limite} ou menos`, extra,
            r.tipo === "FORÇADO" && "última tentativa: se falhar, vem a consequência"];
  if (r.tipo === "SANIDADE") return [r.valor != null && `SAN ${r.valor}: passa com ${r.valor} ou menos`, r.perdaExpr && `perda ${r.perdaExpr}`];
  if (r.tipo === "MELHORIA") return [r.valor != null && `${r.valor}%: melhora com mais de ${r.valor} (ou 96+)`];
  if (r.tipo === "DANO") return [r.cab, r.maximo && `máximo: ${r.maximo}`];
  if (r.tipo === "CARAC") return ["3D6×5 e (2D6+6)×5"];
  return [r.cab];
}

/* qual dezena valeu (com dados de bônus/penalidade, as outras ficam de fora) */
function dezenaUsada(r) {
  if (r.unidade == null) return 0;
  const i = r.dezenas.findIndex(t => ((t + r.unidade) || 100) === r.resultado);
  return i < 0 ? 0 : i;
}
/* os dados na ordem em que aparecem; {sep: "texto"} é um separador entre eles ({rotulo: true}: rótulo alinhado em coluna);
   {quebra: true} começa outra linha */
function pecasRolagem(r) {
  const p = [];
  if (r.dezenas.length && r.unidade != null) {
    const usada = dezenaUsada(r);
    r.dezenas.forEach((t, i) => p.push({ v: { k: "pct", n: t, fora: i !== usada }, extra: i !== usada }));
    p.push({ v: { k: "uni", n: r.unidade } });
  }
  if (r.tipo === "DANO" && r.maximo) p.push({ sep: `máximo ${[...r.maximo.matchAll(/=\s*(-?\d+)/g)].reduce((s, x) => s + +x[1], 0)}` });
  for (const g of r.grupos) {
    const rotulo = r.tipo === "CARAC" ? g.rot : g.rot === "perda" ? "perda"
      : g.rot || (r.grupos.length > 1 || p.length ? `${g.qtd || g.vals.length}D${g.lados}` : "");
    if (r.tipo === "CARAC") {                       /* uma característica por linha, com o rótulo em coluna */
      if (p.length) p.push({ quebra: true });
      p.push({ sep: rotulo, rotulo: true });
    } else if (rotulo || r.tipo === "MELHORIA") p.push({ sep: r.tipo === "MELHORIA" ? "+" : rotulo });
    for (const n of g.vals) p.push({ v: { k: "d", n, lados: g.lados } });
    if (r.tipo === "CARAC") p.push({ sep: `${g.soma ? g.soma + " " : ""}×5 = ${g.total}` });
  }
  if (r.tipo === "SANIDADE" && !r.grupos.length && r.maximo) p.push({ sep: `perda ${r.maximo}` });
  return p;
}

function nivelDoTeste(r) {
  const t = r.res || "";
  if (/^DESASTRE/.test(t)) return "desastre";
  if (/CRÍTICO/.test(t)) return "critico";
  if (/^SUCESSO|^MELHOROU/.test(t)) return "sucesso";
  return "fracasso";
}
function classeDado(r, v) {
  if (!v || typeof v !== "object") return "neutro";
  if (v.k === "pct" || v.k === "uni") {
    if (v.fora) return `${v.k} fora`;
    const n = nivelDoTeste(r);
    return `${v.k} ${n === "critico" ? "suc dez" : n === "sucesso" ? "suc" : n === "desastre" ? "um" : "falhou"}`;
  }
  const forma = `lados${[3, 4, 6, 8, 10, 12, 20].includes(v.lados) ? v.lados : "x"}`;
  if (r.tipo === "SANIDADE") return `${forma} perda`;
  if (r.tipo === "MELHORIA") return `${forma} suc`;
  return `${forma} neutro`;
}
/* só a forma do dado, sem a cor do resultado: a interface já desenha cada dado certo (d6, d100...) antes de rolar */
function formaDado(r, v) {
  if (!v || typeof v !== "object") return "";
  if (v.k === "pct" || v.k === "uni") return v.k;
  return `lados${[3, 4, 6, 8, 10, 12, 20].includes(v.lados) ? v.lados : "x"}`;
}
function rotuloFace(r, v) {
  if (!v || typeof v !== "object") return String(v);
  if (v.k === "pct") return String(v.n).padStart(2, "0");
  return String(v.n);
}
function faceAleatoria(r, v) {
  if (!v || typeof v !== "object") return String(1 + Math.floor(Math.random() * 10));
  if (v.k === "pct") return String(10 * Math.floor(Math.random() * 10)).padStart(2, "0");
  if (v.k === "uni") return String(Math.floor(Math.random() * 10));
  return String(1 + Math.floor(Math.random() * (v.lados || 6)));
}

function resultadoRolagem(r) {
  const t = r.res || "";
  let m;
  if (r.tipo === "SANIDADE") {
    const perdeu = (r.perda.match(/^PERDE (\d+)/) || [])[1];
    const de = (r.perda.match(/\(SAN (\d+) → (\d+)\)/) || []);
    const aviso = r.avisos.find(a => /INT|indefinida|permanente/.test(a));
    if (!perdeu) return { cls: "sucesso", txt: "Sanidade intacta", sub: /^SUCESSO/.test(t) ? "passou no teste: nada perdido" : "nada perdido" };
    const grave = +perdeu >= 5 || /^DESASTRE/.test(t);
    return { cls: grave ? "critica" : "falha", txt: `−${perdeu} de Sanidade${/^DESASTRE/.test(t) ? " (desastre: perda máxima)" : ""}`,
             sub: [de[1] && `SAN ${de[1]} → ${de[2]}`, aviso && aviso.replace(/\s*\(p\.[^)]*\)\s*$/, "")].filter(Boolean).join(" · ") };
  }
  if (r.tipo === "MELHORIA") {
    if ((m = t.match(/^MELHOROU \+(\d+) \((\d+) → (\d+)\)/))) return { cls: "sucesso", txt: `Melhorou +${m[1]}`, sub: `${m[2]} → ${m[3]}` };
    return { cls: "falha", txt: "Não melhorou", sub: "fica como está" };
  }
  if (r.tipo === "DANO") return { cls: "sucesso", txt: `Dano · ${r.total ?? "?"}`, sub: /empala/.test(r.cab) ? "empalamento: máximo + nova jogada" : /Extremo/.test(r.cab) ? "sucesso Extremo: dano máximo" : "pontos de vida, antes da armadura" };
  if (r.tipo === "CARAC") return { cls: "neutro", txt: "Características", sub: t };
  if (r.tipo === "ROLAGEM") return { cls: "neutro", txt: `= ${t.replace(/\s*\(.*\)$/, "")}`, sub: (t.match(/\((.*)\)/) || [])[1] || "" };
  /* TESTE e FORÇADO */
  const forcado = r.tipo === "FORÇADO";
  if (/^DESASTRE/.test(t)) return { cls: "critica", txt: "Desastre!", sub: "algo pior que um fracasso; nem forçar nem Sorte desfazem (p. 89)" };
  if ((m = t.match(/^SUCESSO (CRÍTICO|EXTREMO|SÓLIDO|REGULAR)/))) {
    const nome = { "CRÍTICO": "Crítico", EXTREMO: "Extremo", "SÓLIDO": "Sólido", REGULAR: "Regular" }[m[1]];
    const sub = { "CRÍTICO": "01: algo bom além do objetivo", EXTREMO: "um quinto do valor ou menos", "SÓLIDO": "metade do valor ou menos", REGULAR: forcado ? "o esforço extra valeu" : "" }[m[1]];
    return { cls: m[1] === "CRÍTICO" ? "sucesso brilho" : "sucesso", txt: `Sucesso ${nome}`, sub };
  }
  if ((m = t.match(/^FRACASSO \(alcançou (\w+), precisava (\w+)\)/)))
    return { cls: "falha", txt: "Fracasso", sub: forcado ? `alcançou ${m[1]}, precisava ${m[2]}: vem a consequência` : `alcançou ${m[1]}, precisava ${m[2]}` };
  if (/^FRACASSO/.test(t)) return { cls: "falha", txt: "Fracasso", sub: forcado ? "o teste forçado falhou: vem a consequência (p. 86)" : "fora do combate, dá para forçar o teste (p. 84)" };
  return { cls: "neutro", txt: t, sub: "" };
}
