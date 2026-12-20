# Resumo das regras — Chamado de Cthulhu 7ª edição (edição brasileira)

Páginas do livro = páginas do PDF. Resumo para consulta rápida: na dúvida, leia a página indicada.

## Testes (p. 82-93)

- Role **1D100** (um dado de dezena e um de unidade; 00 + 0 = 100) e tire **igual ou menos** que o valor.
- **Só role quando houver tensão** e o fracasso for interessante (p. 82, 194). Coisa do dia a dia não pede teste.
- O jogador **declara o objetivo** antes de rolar; o Guardião escolhe a perícia ou característica (p. 82).
- **Dificuldade** (p. 82-83): **Regular** = o valor; **Difícil** = metade; **Extremo** = um quinto (arredonda para baixo).
  Contra um ser vivo, a dificuldade sai da perícia dele que se opõe: menos de 50 = Regular; 50+ = Difícil; 90+ = Extremo.
  Contra a natureza ou um objeto, o Guardião julga. Prefira que **os jogadores rolem** (p. 83).
- **Níveis de sucesso** (p. 91): Crítico (01) > Extremo (≤ 1/5) > Sólido (≤ 1/2) > Regular (≤ valor) > Fracasso > Desastre.
  Fora dos testes resistidos, o nível não muda o resultado: passou é passou (p. 83).
- **Crítico (01)**: algo bom além do objetivo; em combate, dano máximo (p. 89).
- **Desastre** (p. 89-90): **100** sempre; **96-100** se o número necessário para passar for **menor que 50**.
  Acontece na hora e não se desfaz com teste forçado nem com Sorte.
- **Sucesso**: o objetivo é alcançado; o jogador pode ajudar a descrever (p. 83). **Fracasso**: o Guardião decide como;
  o primeiro fracasso raramente fere ou custa Sanidade (p. 84).
- **Limites humanos** (p. 88-89): contra uma característica acima de 100 + a do investigador, não há teste. Vários
  investigadores podem somar FOR/TAM (subtraia a do menor primeiro).
- **Vários investigadores no mesmo objetivo** (p. 86-88): o Guardião diz quantos podem tentar; muitas vezes basta um sucesso.
- **Testes combinados** (p. 92-93): uma só rolagem comparada a duas perícias (o Guardião diz se precisa das duas ou de uma).
- **Charme, Lábia, Intimidação, Persuasão** (p. 93): dificuldade pela perícia social ou Psicologia do PNJ (a maior);
  PNJ inclinado a aceitar = sem teste; muito contrário = +1 ou +2 níveis; bom argumento ou arma na mão = -1 nível.
- **Inteligência e Ideia** (p. 90, 199): teste de INT resolve enigmas. **Teste de Ideia**: quando a investigação
  empaca, o jogador de maior INT rola; a pista vem **de qualquer jeito** — o teste decide se vem fácil ou com um custo.
  Dificuldade: pista nunca mencionada = Regular; mencionada = **Difícil** (padrão); deixada óbvia = Extremo.
- **Teste de Saber** (EDU) (p. 90): o que a educação ensina sem ser uma perícia. **Sorte** (p. 90): quando nada
  depende de competência; **teste coletivo de Sorte** = rola quem tem a menor Sorte entre os presentes.

### Forçando o teste (p. 84-86)
- Depois de um fracasso, o jogador pode **forçar**: segunda e **última** tentativa, se ele **justificar** o esforço
  extra ("O que você faz para forçar?"). Passa algum tempo entre as tentativas.
- Antes de rolar, o Guardião pode **prenunciar** o que acontece se falhar ("Se você falhar..."), p. 85.
- Falhou no forçado: o Guardião tem licença total para uma **consequência ruim** (dano, Sanidade, perda de equipamento,
  captura, separação do grupo...), levando a história para o horror. Evite finais súbitos: revés, captura, acordo, desmaio (p. 86).
- **Não se forçam**: Sorte, Sanidade, combate (Lutar, Armas de Fogo, Esquivar), testes resistidos, dano, perda de SAN (p. 85, 91, 104).
- Tentar o mesmo objetivo de novo, em geral, já é um teste forçado (p. 88).

### Dados de bônus e de penalidade (p. 91-92, 114)
- Bônus: role uma dezena a mais e fique com a **menor**; penalidade: fique com a **maior**. Um anula o outro. **No máximo 2.**
- Testes simples: o Guardião ajusta a **dificuldade**. Testes resistidos: o Guardião dá **bônus/penalidade** (p. 92).
- Nunca valem em testes de Sanidade (p. 154).

### Testes resistidos (p. 90-92)
- Os dois lados rolam; ganha o **maior nível de sucesso**. Empate: ganha quem tem o **valor mais alto**
  (fora do combate). Não se forçam. Use com parcimônia fora do combate corpo a corpo.

### Gastar Sorte (regra opcional, p. 99) — em uso nesta mesa (veja `regras-da-casa.md`)
- Depois de um teste de perícia/característica do próprio investigador, gaste Sorte 1 para 1 para baixar o resultado.
- **Não vale** em Sorte, Sanidade, dano, perda de SAN, nem num teste forçado; **ou** força **ou** gasta Sorte.
- Não muda crítico, desastre nem defeito de arma. Gastou Sorte = a perícia **não** ganha marca.
- **Recuperar Sorte** depois de cada sessão: `rolar.py melhoria N --jogador "Nome" --motivo "Recuperação de Sorte"`, com N = o número da Sorte atual (nunca a palavra SORTE) (1D100 > Sorte → +1D10; máximo 99).

## Criação do investigador (p. 30-49)

| Característica | Rolagem | Para quê |
|---|---|---|
| FOR, CON, DES, APA, POD | 3D6 × 5 | |
| TAM, INT, EDU | (2D6+6) × 5 | |
| Sorte | 3D6 × 5 | |
| Pontos de Vida | (CON + TAM) / 10 | arredonda para baixo |
| Sanidade | = POD | máximo 99 − Mythos de Cthulhu |
| Pontos de Magia | POD / 5 | |
| Movimento (MOV) | 7 / 8 / 9 | 7 se DES **e** FOR < TAM; 9 se DES **e** FOR > TAM; senão 8. −1 por década a partir dos 40 |

- Comando: `py -3.12 ferramentas/rolar.py caracteristicas --jogador "Nome"` (rola as nove de uma vez).
- **Idade** (p. 32): 15-19: −5 entre FOR e TAM, −5 EDU, Sorte rola 2× (fica a maior). 20-39: 1 melhoria de EDU.
  40-49: 2 melhorias de EDU, −5 entre FOR/CON/DES, APA −5. 50-59: 3 melhorias, −10, APA −10.
  60-69: 4 melhorias, −20, APA −15. 70-79: 4, −40, APA −20. 80-89: 4, −80, APA −25.
  Melhoria de EDU = `rolar.py melhoria EDU` (1D100 > EDU → +1D10, máximo 99).
- **Dano Extra (DX) e Corpo** (p. 33), por FOR + TAM:

| FOR+TAM | 2-64 | 65-84 | 85-124 | 125-164 | 165-204 | 205-284 | 285-364 | 365-444 | 445-524 |
|---|---|---|---|---|---|---|---|---|---|
| DX | −2 | −1 | 0 | +1D4 | +1D6 | +2D6 | +3D6 | +4D6 | +5D6 |
| Corpo | −2 | −1 | 0 | +1 | +2 | +3 | +4 | +5 | +6 |

- **Ocupação** (p. 39-41): perícias da ocupação, **pontos ocupacionais** pela fórmula da ocupação (ex.: EDU×4) e a
  faixa de **Nível de Crédito** (que se compra com esses pontos). **Interesses pessoais**: INT×2 em quaisquer perícias
  (nunca Mythos de Cthulhu). Lista de perícias e valores-base na p. 56 e na ficha-modelo.
- **Antecedentes** (p. 42-45): Descrição Pessoal, Ideologia/Crenças, Pessoas Significativas, Locais Importantes,
  Pertences Queridos, Características (pelo menos 3) e uma **conexão-chave** (a mais importante).
- **Dinheiro** (Tabela II, p. 47), pelo Nível de Crédito (NC):

| NC | Anos 1920: dinheiro · patrimônio · nível de gastos | Moderno: dinheiro · patrimônio · gastos |
|---|---|---|
| 0 Pobretão | $0,50 · nenhum · $0,50 | $10 · nenhum · $10 |
| 1-9 Pobre | NC×1 · NC×10 · $2 | NC×20 · NC×200 · $40 |
| 10-49 Médio | NC×2 · NC×50 · $10 | NC×40 · NC×1.000 · $200 |
| 50-89 Abastado | NC×5 · NC×500 · $50 | NC×100 · NC×10.000 · $1.000 |
| 90-98 Rico | NC×20 · NC×2.000 · $250 | NC×400 · NC×40.000 · $5.000 |
| 99 Ricaço | $50.000 · $5M+ · $5.000 | $1 milhão · $100M+ · $100.000 |

- **Outros métodos** (p. 47-48): refazer se 3+ características abaixo de 50; trocar os valores rolados de lugar;
  **460 pontos** entre as 8 (15 a 90 cada); **tiro rápido**: 40, 50, 50, 50, 60, 60, 70, 80 e perícias ocupacionais
  70, 60, 60, 50, 50, 50, 40, 40, 40 (incluindo o Nível de Crédito) + quatro perícias com +20.

## Fase de desenvolvimento (p. 94-99)

- Perícia usada **com sucesso** em jogo ganha uma **marca** (não com dado de bônus, nem com Sorte gasta; no resistido,
  só o vencedor). Mythos de Cthulhu e Nível de Crédito nunca se marcam.
- No fim do cenário (ou de um capítulo da campanha), para cada perícia marcada: `rolar.py melhoria VALOR`
  (1D100 **maior** que o valor, ou acima de 95 → +1D10). Apague as marcas. Chegou a 90+: **+2D6 de Sanidade**.
- Ainda na fase: Autoajuda (p. 167), revisar Nível de Crédito (p. 96-97), reduzir em 1 cada perda registrada por
  entidade (p. 169), mudar a conexão-chave (p. 95).

## Combate (p. 100-129)

- **Declare a intenção** em palavras, não em regra; o Guardião diz qual perícia rolar (p. 102).
- **Ordem**: DES, da maior para a menor; empate, a maior perícia de combate. **Arma de fogo já sacada: DES + 50** (p. 102, 112).
- Cada um, na sua vez: atacar (Lutar/Armas de Fogo), manobra, fugir, conjurar, ou outra ação (p. 102).
- **Corpo a corpo** é teste resistido (p. 103). O atacado escolhe:
  - **Contra-atacar** (Lutar × Lutar): quem tiver o maior nível causa dano; **empate: o atacante vence**.
  - **Esquivar** (Lutar × Esquivar): o atacante só acerta com nível maior; **empate: quem esquiva vence**.
  - Ambos falharam: nada acontece. PNJs e monstros costumam contra-atacar (p. 104).
- **Dano** (p. 103): soco/chute 1D3 + DX. **Sucesso Extremo no seu turno** (não contra-atacando): arma que não empala
  = dano **máximo** (arma + DX); arma que empala (lâmina, bala) = **máximo + uma jogada da arma** (`rolar.py dano ... --empala`).
- **Manobras** (p. 105-106): compare o **Corpo**: 1 menor = 1 dado de penalidade; 2 menor = 2; 3+ menor = impossível.
  Sucesso: desarmar, derrubar, segurar (1 dado de penalidade para o alvo ou de bônus para os aliados), escapar, empurrar.
- **Surpresa** (p. 106-108): quem não percebe o ataque leva acerto automático (salvo desastre) ou o atacante ganha 1 bônus.
- **Desvantagem numérica** (p. 108): depois que o alvo já esquivou/contra-atacou na rodada, os próximos golpes
  corpo a corpo contra ele ganham 1 dado de bônus.
- **Armadura** reduz o dano (não de magia, veneno, afogamento) (p. 108). Não se forçam testes de combate (p. 104).

### Armas de fogo (p. 112-118)
- Não é resistido: role contra a perícia. Dificuldade pela **distância**: até o alcance base = Regular; até 2× = Difícil;
  até 4× = Extremo. Fracasso nunca causa dano. **DX não se soma** em armas de fogo.
- **Bônus**: mirar 1 rodada; **queima-roupa** (até DES/15 metros); alvo grande (Corpo 4+).
- **Penalidade**: alvo buscou cobertura (Esquivar; perde o próximo ataque); cobertura de metade do corpo; alvo correndo
  (MOV 8+); alvo pequeno (Corpo −2); vários tiros de pistola na rodada (1 por tiro, todos); recarregar e atirar; atirar num
  corpo a corpo. Mais de 2 penalidades: sobe a dificuldade.
- **Defeito**: resultado ≥ o defeito da arma = não dispara (p. 118). Rajadas e automáticas: p. 114-118.
- Armas comuns (Tabela XVII, p. 401-405): faca pequena 1D4+DX; faca grande 1D8+DX; porrete 1D8+DX; machadinha
  1D6+1+DX; revólver .38 1D10 (15 m, 1-3 tiros); revólver .45 1D10+2; espingarda cal. 12: 4D6/2D6/1D6 (10/20/50 m);
  submetralhadora Thompson 1D10+2 (20 m).

### Ferimentos e cura (p. 119-123)
- Um ataque que tira **metade ou mais dos PV máximos** = **Lesão Grave**: marque, o investigador cai, teste de **CON**
  para não desmaiar. Mais que os PV máximos de uma vez = **morte**.
- **0 PV** sem Lesão Grave: inconsciente, cura sozinho. **0 PV com Lesão Grave = Morrendo**: teste de CON ao fim de cada
  rodada; falhou, morre. Só **Primeiros Socorros** estabiliza (1 PV temporário; depois CON a cada hora) e depois
  **Medicina** (desmarca Morrendo, +1D3 PV, uma semana de repouso).
- **Primeiros Socorros**: até 1 hora depois, +1 PV (uma vez; de novo = forçado). **Medicina**: 1 hora, +1D3 PV
  (no dia seguinte, precisa de sucesso Sólido).
- **Recuperação**: dano normal, 1 PV por dia. Lesão Grave: teste de CON por **semana** (+1D3; Extremo +2D3);
  +1 bônus com cuidado médico, +1 penalidade em ambiente ruim. A Lesão Grave sai com sucesso Extremo ou ao voltar a
  metade dos PV.
- Outras formas de dano (quedas, fogo, afogamento, venenos): p. 123-125.

## Sanidade (p. 152-169)

- **Teste de Sanidade**: 1D100 ≤ SAN atual. Perda escrita "**sucesso/fracasso**", ex.: 0/1D6. **Desastre = perda máxima.**
  Sem dados de bônus/penalidade; sem gastar Sorte. Fracassou: **ação involuntária** por um instante (pular de susto,
  gritar, congelar, atirar...) (p. 154). Comando: `rolar.py sanidade SAN 0/1D6 --hoje PERDIDO_HOJE`.
- Exemplos de perda (p. 155): animal mutilado 0/1D2 · cadáver 0/1D3 · cadáver mutilado 1/1D4+1 · morte violenta de
  um amigo 0/1D6 · carniçal 0/1D6 · alguém que você sabe estar morto 1/1D6+1 · tortura 0/1D10 · morto que se ergue 1/1D10 ·
  o Grande Cthulhu 1D10/1D100. A perda é pelo **encontro**, não por criatura.
- **SAN máxima** = 99 − Mythos de Cthulhu (p. 155).
- **Insanidade temporária** (p. 155-156): perdeu **5+ de uma vez** → teste de **INT**. **Passou** = entende o que viu e fica
  temporariamente insano (1D10 horas); falhou = reprime a memória.
- **Insanidade indefinida** (p. 156): perdeu **1/5 da SAN** (do começo do "dia") num dia → indefinidamente insano.
- **SAN 0** = insanidade permanente: o investigador sai de jogo (p. 156).
- **Acesso de loucura** (p. 156-158): o Guardião controla o investigador por um tempo; durante ele, não se perde mais SAN.
  Tempo real (com outros por perto): 1D10 rodadas, **Tabela VII** (1D10): 1 amnésia · 2 deficiência psicossomática ·
  3 violência · 4 paranoia · 5 pessoa significativa · 6 desmaio · 7 fuga em pânico · 8 histeria · 9 fobia · 10 mania.
  Resumo (sozinho): 1D10 horas, **Tabela VIII** (1D10): 1 amnésia · 2 roubado · 3 machucado · 4 violência ·
  5 ideologia · 6 pessoa significativa · 7 internado · 8 fuga · 9 fobia · 10 mania. A cada acesso, mude ou acrescente
  um item dos antecedentes. Fobias (Tabela IX) e manias (Tabela X): p. 160-161.
- **Insanidade latente** (p. 158-159): o jogador volta a controlar; **qualquer** nova perda de SAN = outro acesso.
  O Guardião pode mostrar **delírios**; o jogador pode pedir um **Exame da Realidade** (teste de SAN: sucesso vê a
  verdade; fracasso perde 1 SAN e, se insano, tem um acesso) (p. 162). Fobia presente: 1 dado de penalidade em tudo
  que não for lutar ou fugir.
- **Mythos** (p. 164): a 1ª insanidade ligada ao Mythos dá +5 em Mythos de Cthulhu; as seguintes, +1.
- **Recuperação** (p. 164-168): temporária passa com 1D10 horas ou uma noite de sono segura. Indefinida: um mês de
  tratamento por teste (cuidado particular 01-95 / internação 01-50: +1D3 SAN e teste de SAN para curar).
  Psicoterapia: +1D3 por mês. **Autoajuda**: passar tempo com algo dos antecedentes (p. 167).
  **Recompensa** ao fim de um cenário bem-sucedido (ex.: +1D6 SAN para todos) (p. 167).
- **Acostumando-se** (p. 169): ninguém perde por um mesmo tipo de monstro mais do que a perda máxima dele; anote em
  "Encontros com entidades estranhas" e reduza 1 a cada fase de desenvolvimento.

## Magia (p. 170-181)

- **Pontos de Magia** = POD/5; voltam 1 por hora. Sem PM, o gasto sai dos **PV** (p. 176).
- Aprender um feitiço não custa SAN; **conjurar custa** (o custo está no feitiço). A primeira conjuração pede um
  teste de conjuração (p. 176-177); forçar = pagar o custo × 1D6.
- **Tomos** (p. 173-176): a leitura inicial dá Mythos de Cthulhu e custa SAN (sem teste); estudo completo leva semanas.
- Grimório (feitiços) p. 240-265; tomos p. 222-239; artefatos p. 266-275.

## Perseguições (p. 130-151)

- **Teste de velocidade**: CON (a pé) ou Dirigir Automóveis: Extremo +1 MOV; fracasso −1 MOV. Fugitivo com MOV maior
  escapa; senão, a perseguição começa com o perseguidor 2 locações atrás (p. 132-133).
- Rodadas de perseguição: ações de movimento pela diferença de MOV, riscos e barreiras com testes, conflitos (p. 133-145).

## Monstros (p. 276-343)
- Cada monstro tem a perda de SAN, ataques, armadura e feitiços. Pronúncias na p. 280. Algumas entidades nunca ficam
  em desvantagem numérica.
