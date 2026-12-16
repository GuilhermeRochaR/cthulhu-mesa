# Mesa de Chamado de Cthulhu com o Claude Code

O Claude é o Guardião (o Narrador); você joga pelo terminal ou pela interface gráfica. A crônica fica salva nos arquivos desta pasta,
então dá pra parar e continuar em qualquer dia.

## Instalação fácil (Windows): o instalador

1. Baixe o **[CthulhuMesa-Instalador.exe](../../releases/download/instalador/CthulhuMesa-Instalador.exe)**
   (na página do repositório: *Releases* → *Instalador da mesa*).
2. Rode o instalador. O Windows pode avisar "O Windows protegeu o computador" (o instalador não tem assinatura
   digital): clique em **Mais informações → Executar assim mesmo**.
3. No assistente:
   - **Modelos de IA local** (microfone e imagens offline): marque para baixar agora, ou deixe para depois.
     Dá para baixar a qualquer hora pela engrenagem **⚙ → Modelos de IA local** da mesa.
   - **Livro de regras**: indique o seu `livro.pdf` e, se tiver, o `livro.txt` (o livro não vem junto: tem direitos autorais).
4. Uma janela azul instala sozinha o que faltar: Python 3.12, Git, Claude Code e os pacotes.
5. No fim, deixe marcado **"Entrar na conta do Claude"**: entre com a sua conta, confie na pasta e digite `/exit`.
   (Sem assinatura do Claude? Use uma chave da DeepSeek: ⚙ → Narrador → DeepSeek.)
6. Para jogar: atalho **Chamado de Cthulhu** (Menu Iniciar ou Área de Trabalho).

**Atualizações automáticas:** toda vez que você abre a mesa pelo atalho, ela procura uma versão nova no GitHub
e se atualiza sozinha. A sua campanha, as fichas, o livro e as configurações nunca são tocados.

## Para quem desenvolve: publicar atualizações

Esta pasta é o repositório. A atualização automática **não roda aqui** (só nas cópias instaladas, que têm a pasta `.instalacao/`).
- Mudou algo? Faça o commit e o *Push* no **GitHub Desktop**. Pronto: quem instalou recebe na próxima vez que abrir a mesa.
- Nunca vão para o GitHub (veja `.gitignore`): `campanha/`, fichas, `livro.pdf`/`livro.txt`, 
  `config-interface.json`, `regras-da-casa.md` e as músicas.
- Gerar o instalador de novo (só se mudar a pasta `instalador/`; não precisa a cada atualização):
  `py -3.12 instalador/compilar.py --publicar` (precisa do Inno Setup 6 e do GitHub CLI logado: `gh auth login`).
- **Motor compartilhado:** as mesas de Vampiro, Lobisomem e Chamado de Cthulhu usam o mesmo motor (interface, grupo,
  microfone, imagens, trilha, notas, itens, combate, atualização, testes). O que é próprio de Chamado de Cthulhu fica em `ferramentas/sistema.py`,
  `sistema.js`, `sistema.css`, `glossario.js`, `rolar.py`, `criar-ficha.html`, `CLAUDE.md`, `regras/`, `modelos/`,
  `personagens/ficha-modelo.md` e `testes/sistema_teste.py`. Para mudar o motor, mude numa mesa e, na pasta `RPG`,
  rode `py -3.12 sincronizar_motor.py --de Cthulhu` (copia para as outras); depois `Testar.bat` em cada uma.

## Instalação manual (Windows, uma vez só)

0. **O livro** — copie o seu PDF do *Chamado de Cthulhu* 7ª edição para `regras/` com o nome `livro.pdf`.
   Se não tiver o `regras/livro.txt`, a mesa gera um a partir do PDF na primeira abertura. As tabelas que no livro são
   imagem (dinheiro, armas, ficha) saem pela metade no texto: as principais estão em `regras/resumo.md`, e o Guardião
   lê as outras direto do PDF.

1. **Python 3.12** — baixe em python.org (versão 3.12).
   Na instalação, marque "Add python.exe to PATH". Teste no terminal: `py -3.12 --version`
3. **Teste as ferramentas** dentro desta pasta:
   ```
   py -3.12 ferramentas/rolar.py teste 55 --motivo "teste"
   py -3.12 ferramentas/rolar.py sanidade 50 1/1D6 --motivo "um corpo no porão"
   ```
   A primeira fala demora (baixa o modelo); as seguintes levam alguns segundos para gerar.
   Se o comando `py -3.12` não funcionar no seu PC, troque por `python` no `CLAUDE.md`.
4. **Claude Code** — instale seguindo docs.claude.com (Claude Code) e entre com a sua conta do Claude.

## Jeito mais fácil: o atalho "Chamado de Cthulhu" (Iniciar.bat)

Tudo se faz pela janela da mesa, com botões no topo:
- **Campanha**: começar uma campanha nova (a atual fica guardada em `campanhas-salvas/`, com as fichas) ou
  carregar uma guardada. Numa campanha nova, o Guardião já começa a Sessão Zero.
- **Personagem**: **Criar um personagem novo** abre o assistente de investigador passo a passo; no fim, **Enviar para a mesa** e
  a ficha aparece sozinha. Também dá para escolher uma ficha que já existe.
- **Jogar em grupo**: abre a mesa para os amigos na hora, sem fechar nada (veja abaixo).
- **⚙ Configurações**: Narrador (Claude ou DeepSeek), **Ilustrações** e **Microfone**. Começam
  **desligados**; ligue ali quando quiser (os modelos de IA local se baixam na mesma janela).

Ao abrir, a mesa pergunta **qual crônica jogar**: as solo e as em grupo aparecem separadas, com o resumo de onde a história parou
e o personagem que você usava. Dá para começar uma crônica nova, solo ou em grupo, ali mesmo.
Crônica em grupo só anda com pelo menos mais um jogador da crônica na mesa.

**Use sempre o atalho "Chamado de Cthulhu" (`Iniciar.bat`)**: ele procura atualização antes de abrir a mesa.
(`Interface.bat` abre a mesa sem procurar atualização; `Grupo.bat` abre direto a mesa em grupo.)

## Jogar em grupo pela internet

Um de vocês é o **anfitrião**: o Claude roda no PC dele, e o uso sai da conta dele. Os amigos só precisam de um navegador
(celular também).

1. Abra a mesa e clique em **Jogar em grupo** (ou dê dois cliques em `Grupo.bat`). Você vira o anfitrião (★).
2. Clique em **Convidar**. Na primeira vez, clique em **Instalar e criar o link**: a mesa instala sozinha o cloudflared
   (programinha gratuito do Cloudflare que cria o link sem mexer no roteador; o Windows pode pedir permissão).
3. **Copiar convite** e mande para os amigos. O link do convite já leva a senha: quem abre por ele só digita o nome.
   O link muda a cada abertura; a senha fica a mesma (⚙).
4. Cada amigo entra e escolhe ou **cria o personagem** (botão Personagem → Criar um personagem novo
   → Enviar para a mesa). Você também cria o seu.
   - **No celular** a mesa tem uma barra embaixo (**Cena · Ficha · Notas · Dúvidas**), os vitais (Pontos de Vida, Sanidade,
     Sorte e Pontos de Magia) sempre à vista no alto da cena e o menu **☰** (Personagem, tamanho do texto, manter a tela acesa, vibrar).
     Um toque num termo sublinhado ou num item da ficha mostra a explicação. No celular, Enter quebra a linha e o botão envia.
5. **Campanha nova juntos:** botão **Campanha → Começar uma campanha nova** (a atual fica guardada). A tela de todos
   recarrega; cada um cria o investigador e você clica em **Começar a Sessão Zero**. O Guardião combina com o grupo
   a época e a cidade, o mistério de partida, o tom e os limites, e dá a cada um um motivo para entrar na história.
6. **Rodadas:** cada um declara a ação do personagem. Quando todos declararem, a rodada fecha sozinha em 3 segundos
   (o anfitrião também pode fechar antes). O Narrador responde a todos de uma vez. Dá para mudar ou retirar a ação até a rodada fechar.
   - **🔒 Ação privada:** só você e o Narrador veem. Ele responde em privado o que só o seu personagem percebe.
   - **Conversa da mesa:** papo entre os jogadores, fora do jogo. O Narrador não lê.
   - **🍀 Se falhar por pouco, gasto Sorte / 💪 Se falhar, forço o teste:** marque junto com a ação. Se ela pedir um
     teste, o Guardião já rola com isso, sem gastar uma rodada só para perguntar (também funciona no modo solo).
   - **Prazo da rodada** (⚙ do anfitrião): a rodada fecha sozinha 1 a 10 minutos depois da primeira ação, mesmo que
     alguém não tenha declarado (o personagem dele fica parado). A faixa da rodada mostra a contagem.
   - **Se o Narrador falhar** (internet caiu, Claude sobrecarregado, limite de uso): aparece o motivo em português e
     as ações continuam na rodada. O anfitrião toca em **Fechar rodada** para tentar de novo.
   - **Combate:** uma faixa acima da rodada mostra a ordem pela DES, de quem é a vez e como cada um está.
   - **📜 Resumo até aqui** (aba Dúvidas): o Narrador resume a história só com o que o seu personagem sabe.
8. Para voltar a jogar sozinho: **Convidar → Encerrar o grupo** (o link deixa de funcionar).

A conversa do grupo fica em `campanha/chat-grupo.jsonl`, separada do modo solo. Opções avançadas: `Grupo.bat --rede`
também aceita conexões pela rede local ou Tailscale; `Grupo.bat --sem-tunel` não abre o túnel.

## O que esta mesa tem de Chamado de Cthulhu

- **Ficha** (`personagens/ficha-modelo.md`): as oito características com metade e quinto; Pontos de Vida, Lesão grave,
  Morrendo e Inconsciente; Sanidade (inicial, máxima e atual) e a insanidade; Sorte; Pontos de Magia; Movimento, Dano
  Extra e Corpo; as perícias com o valor-base e a marca da fase de desenvolvimento; a tabela de armas; os antecedentes
  com a conexão-chave; as finanças pelo Nível de Crédito.
- **Painel:** barras de PV e Sanidade com os limites que importam (Lesão Grave; 5+ de uma vez pede teste de INT; o
  quinto da SAN num dia vira insanidade indefinida), as características com metade e quinto, as perícias (o botão
  esconde as que estão na base) e o combate com a perícia de cada arma.
- **Dados:** `rolar.py` rola o d100 de verdade (dezena + unidade, com dados de bônus e de penalidade), dá o nível do
  sucesso (Regular, Sólido, Extremo, Crítico) e o desastre; faz o teste forçado, o teste de Sanidade com a perda, o dano
  (com dano máximo e empalamento), a melhoria da fase de desenvolvimento e as características de um investigador novo.
  A interface desenha a dezena e a unidade e apaga a dezena descartada.
- **Caixinhas:** 🍀 gastar Sorte se falhar por pouco (regra opcional da p. 99, em uso) e 💪 forçar o teste se falhar.
- **Cena:** `campanha/estado-atual.md` tem "Data e hora no jogo", "Local", "Clima e luz" e a SAN perdida hoje.
- **Trilha sonora:** climas `investigacao` (bibliotecas, arquivos, interrogatórios), `horror` (quando o Mythos aparece)
  e `ritual` (cultos e feitiços), além dos de sempre.
- **Criação de investigador** (`ferramentas/criar-ficha.html`): as características pelos quatro métodos do livro (rolar,
  escolher onde pôr, 460 pontos, tiro rápido), a idade, as 28 ocupações da p. 40-41 com as perícias e o Nível de
  Crédito, os pontos de ocupação e de interesses pessoais, os antecedentes com as tabelas da p. 43-45, o dinheiro da
  Tabela II e as armas da Tabela XVII.
- **Regras:** `regras/resumo.md` resume as regras com páginas e as tabelas (características, idade, Dano Extra, dinheiro,
  armas comuns, perdas de Sanidade, loucura); `regras/regras-da-casa.md` guarda as decisões da mesa.

## Jogar Vampiro, Lobisomem e Cthulhu no mesmo PC

Cada mesa usa as suas portas (interface 8765 / 8766 / 8767), então dá para deixar mais de uma aberta.
O Whisper, as imagens offline, o Python e o Claude Code são instalados uma vez só e servem para todas as mesas.

## Como jogar

1. Abra o terminal nesta pasta e rode `claude`.
2. (Opcional) Monte seu investigador antes: abra `ferramentas/criar-ficha.html` no navegador,
   siga as 9 etapas e no fim clique em **Baixar .md** (ou **Copiar ficha**). Salve o arquivo em `personagens/`.
3. Diga: **"Vamos começar a Sessão Zero."** O Guardião monta a crônica e o investigador com você
   (se a ficha já estiver em `personagens/`, ele só confere e segue para a primeira cena).
4. Nas próximas vezes: **"Vamos continuar a crônica."**
5. Comandos úteis durante o jogo:
   - `(pergunta fora do jogo)` — entre parênteses, ex.: `(quanta Sanidade eu tenho?)`
   - `fim da sessão` — ele resume, recupera a Sorte de cada um e deixa o gancho anotado (no fim do cenário, a fase de desenvolvimento)
6. Dica: aperte **Shift+Tab** pra deixar o Claude Code aceitar edições automaticamente; assim ele não
   pede confirmação toda vez que atualizar a ficha. Os comandos de dados já estão liberados em `.claude/settings.json`.

## Jogar falando (botão 🎤)

Toque no **🎤** ao lado da caixa de texto, fale e toque de novo: o texto aparece na caixa, já corrigido, para você revisar e enviar.
Com o **Whisper** instalado (⚙ → Modelos de IA local → Microfone), a fala de cada aparelho vem para o PC do anfitrião
e a placa de vídeo transcreve; é o padrão. Sem ele (ou com "Botão 🎤 transcreve neste PC" desligado), o 🎤 usa o
reconhecimento de voz do navegador (Chrome, Edge, Safari).

## O que tem aqui

| Pasta/arquivo | O quê |
|---|---|
| `CLAUDE.md` | Instruções do Guardião (o Claude Code lê sozinho) |
| `campanha/` | Memória da crônica: estado atual, PNJs, locais, pontas soltas, resumos de sessão |
| `personagens/` | Fichas |
| `regras/livro.pdf` e `livro.txt` | O livro e o texto dele para busca (as tabelas em imagem só no PDF) |
| `regras/resumo.md`, `indice-livro.md` | Resumo das regras e mapa de páginas |
| `ferramentas/rolar.py` | Dados de verdade: testes de d100, Sanidade, dano, melhoria (log em `campanha/rolagens.log`) |
| `Iniciar.bat` | Atalho principal: procura atualização e abre a mesa |
| `Testar.bat`, `testes/` | Testa a mesa inteira em ~30 s numa cópia descartável (Narrador falso: não gasta o plano nem mexe na campanha) |
| `ferramentas/combate.py` | Painel de combate da interface (o Guardião usa) |
| `ferramentas/mesa.py` | Guardar / carregar / zerar campanha |
| `campanhas-salvas/`, `modelos/` | Campanhas guardadas e os arquivos em branco de uma campanha nova |
| `ferramentas/criar-ficha.html` | Assistente de criação de investigador (abre no navegador; gera também o PDF da ficha) |

## Falar em vez de digitar

**Falar em vez de digitar:** o botão 🎤 ao lado da caixa de texto usa o reconhecimento de voz do navegador
(Chrome, Edge e Safari; no Firefox o botão não aparece). Toque, fale e toque de novo; revise e envie.

## Uso
Uma sessão longa e falada gasta bastante do limite do plano. Se bater no limite, é só esperar renovar:
o estado fica salvo.
