# Reels semanal do @jacksonbueno.adv — passo a passo

> ## REGRA DOS PRAZOS (titular, 30/12/2026). Vale acima de qualquer outro trecho, para legenda, texto de tela e NARRAÇÃO
> Nunca dizer "prazo máximo de 2 anos" nem "até 2 anos" como limite único (em acidente de trabalho há ações de 5 anos e exceções). Na fala: não citar número; dizer só que existe prazo na Justiça e que, se passar, a pessoa pode perder o direito. Na legenda, se citar número: "regra geral", "há exceções", "consulte o seu caso". Texto completo em `VISIBILIDADE.md`.

> ## PADRÃO CINEMA (aprovado pelo titular em 25/12/2026). Vale acima de qualquer outro trecho deste guia e do texto da tarefa
> **1. Se existir `reels/<hoje>/reel.mp4` sem `publicado.txt`, o Reels de hoje JÁ ESTÁ PRONTO:** não produza outro e não refaça. Confira os links raw, espere até 12:00 e publique com `reel.mp4`, `capa.jpg` e `legenda.txt`; use `primeiro_comentario` do spec.json; grave `publicado.txt`; atualize `reels/serie/fila.md`.
> **2. Sequência (ordem do titular em 25/12/2026):** a partir da semana de 28/12, **1 VÍDEO REAL e, na sequência, 1 HISTÓRIA em desenho**, sempre alternando. **Quarta = vídeo real** (30/12, 06/01...): clipes de `ferramentas/reels/stock/`, 20 a 45 s, "A empresa disse...", doenças do trabalho, listas. **Sábado = história** (02/01, 09/01...): novela "Casos do Dr. Jackson", 45 a 60 s, continuando a história; de vez em quando "O que acontece com o seu corpo". Na dúvida, veja `"tipo"` no spec.json do último publicado e faça o outro; grave sempre `"tipo": "video"` ou `"tipo": "historia"`. "História" aqui é o DESENHO, não o antigo formato de `estilo_historia.py`. A contagem "1 episódio a cada 3" e a alternância painel/história antiga não valem mais. Reavaliar com o titular em 25/01/2027.
> **2a. Tema e texto (aprovado em 25/12/2026):** siga `dados/regra_pauta.md`: nota mínima 70, maior nota livre primeiro, e os 7 pontos do texto para aparecer em todas as buscas. Vale no lugar da escolha de tema das seções antigas.
> **2b. Vídeo real no padrão cinema:** modelo em `ferramentas/cinema/amostra_video_real.py`: clipe em tela cheia ligado à fala, corte a cada 1 a 2,5 s, zoom lento, cor única, título no quadro 0, um texto por vez no centro, sem selo, pílula, logo ou preto e branco escuro. Não repetir clipe em 90 dias.
> **2c. Vídeo real em lista numerada:** modelo em `ferramentas/cinema/lista_2027.py` (número grande dourado, clipes, foto do titular no prazo). História mais recente: `ferramentas/cinema/ep04.py` (novos cenários `fabrica` e `casa_noite`, personagens `medico` e `sindicato`).
> **3. Imagem:** motor `ferramentas/cinema/cinema.py` (personagens, cenários, câmera, luz); modelo completo em `ferramentas/cinema/ep03.py`. Título escrito já no quadro 0; corte a cada 1 a 2,5 s; um texto por vez, centralizado, blocos de 2 a 4 palavras que façam sentido sozinhos; margens de 150 px; personagem no centro; sem selo, pílula ou cartões empilhados. Site discreto no rodapé.
> **3b. Crachá:** o personagem do Dr. Jackson usa SEMPRE o crachá legível "JACKSON BUENO · ADVOGADO" (já está no motor); a legenda nunca pode cobrir o crachá.
> **4. Som:** -14 LUFS (loudnorm), voz do AI Studio.
> **5. Final:** pedir para mandar a quem precisa, depois WhatsApp; cartela final com próximo episódio, WhatsApp (31) 99979-2020 e site.
> **6. Legenda:** sempre a linha "💬 Comente DIREITO que eu te mando o meu WhatsApp no direct." (a Meta responde sozinha: regra automática ligada em 25/12/2026); WhatsApp (31) 99979-2020 escrito e "link do perfil" (link na legenda não é clicável). Base legal na legenda; na fala, no máximo uma lei.
> **7. Conferir** com `--folha` (dois quadros por plano) e `--capa` antes de gerar. Arquivo final abaixo de 60 MB.

> **Regra universal do titular (14/11/2026):** antes de produzir qualquer coisa, leia e aplique `VISIBILIDADE.md` (na raiz do repositório): cada peça deve ajudar o Dr. Jackson Bueno a aparecer nas buscas do Google, das IAs e das redes pelos serviços dele.

Dois Reels por semana (quarta e sábado), publicado às **12h (horário de Brasília)**, e um **story às 18h** do mesmo dia avisando do Reels.
Português do Brasil, linguagem simples, sem juridiquês. O titular revisa depois e avisa se algo precisar mudar.

> **Série (09/12/2026):** a cada 3 Reels tradicionais, o próximo é um episódio da série "Casos do Dr. Jackson" (veja `reels/serie/README.md`). Episódios da série não entram na alternância painel/história abaixo.

> ## REGRA DE NARRAÇÃO (ordem do titular, 14/12/2026). Vale acima de qualquer outro trecho deste guia e do texto da tarefa
> Toda narração usa **voz da biblioteca do Google AI Studio** (https://aistudio.google.com/generate-speech, conta jacksonbueno.adv@gmail.com,
> navegador do app no computador do titular): **Fola** (mulher) e **Daro** (homem), a mais humana possível: fala de conversa,
> frases curtas, pausas e entonação naturais, instrução de estilo pedindo tom caloroso, sem ar de locutor.
> **Proibido Chatterbox, Piper ou outra voz sintética, mesmo como reserva.** Sem acesso ao AI Studio: deixe roteiro e legenda
> **Pronúncia: CAT se fala "Cáti"** (no texto enviado à voz escreva "Cáti"; na tela e na legenda continua "CAT").
> prontos, NÃO publique e avise o titular por PushNotification.

## Capa e vídeo (ordem do titular, 14/12/2026)

- **Capa de impacto**: a pessoa tem que parar só de ver. No estilo história, a primeira cena é `"kind": "impacto"` (`estilo_historia.py`): vídeo em tela cheia do problema, foco vermelho pulsando no ponto da dor (`dor`), título gigante de 2 linhas com 2 a 4 palavras, nas palavras do trabalhador (ex.: SUA MÃO / *FORMIGA?*), pílula vermelha com a promessa sem garantia (`selo`, ex.: PODE SER DO TRABALHO) e a foto do titular só no selo redondo. Tudo dentro do recorte 3:4 (y 240 a 1680).
- **Vídeo em todas as cenas**: nenhuma cena de fundo liso, papel ou espaço vazio. Use `"kind": "foto"` com um clipe diferente em cada cena, ligado ao que se fala.
- **Elegância**: paleta azul-escuro, dourado e pergaminho, vídeo dessaturado, vermelho só no foco da dor e na pílula da capa. Sem poluir: no máximo um carimbo por vídeo.
- Antes de publicar, conferir a capa e uma prévia de todas as cenas (`--preview`).

## Dois formatos de Reels, alternados (pedido do titular, 26/11/2026)
Os Reels de quarta e sábado alternam entre dois formatos. Tudo o que vale para os dois (publicar às 12h, legenda, primeiro comentário,
regra dos 90 dias para os clipes, verdade jurídica, `VISIBILIDADE.md`) continua igual.

| formato | `"estilo"` no spec | gerador | aparência |
|---|---|---|---|
| **painel** (o de sempre) | `"painel"` (ou ausente, nos Reels antigos) | `reels.py` | azul-marinho e âmbar, duas vozes, cartões numerados — as regras das seções abaixo |
| **história** (novo) | `"historia"` | `estilo_historia.py` | identidade do site e do feed: azul-toga, dourado, Playfair Display com itálico dourado, selo JB |

**Como escolher o formato do dia:** veja o `"estilo"` do spec.json do último Reels já publicado (a pasta mais recente de `reels/` com
`publicado.txt`). Se foi `"historia"`, faça `painel`; se foi `"painel"` ou não tem o campo, faça `historia`. Sempre grave o `"estilo"` no spec novo.
Previsão: sáb 28/11 história (pronto em `reels/2026-11-28`), qua 02/12 painel, sáb 05/12 história, e assim por diante.

### Formato história — como fazer
- Modelo pronto: `reels/2026-11-28/spec.json` (copie a estrutura). Os tipos de cena e campos estão no cabeçalho de `ferramentas/reels/estilo_historia.py`:
  `cover` (primeira cena, vira a capa; vídeo de banco em preto e branco + selo redondo com a foto do titular), `foto`, `papel` (fundo pergaminho
  com foto colada, selo ou carimbo), `texto`, `fecho` (foto do titular em preto e branco + botão verde do WhatsApp). `*palavra*` no título = itálico dourado.
- Estrutura que funciona (8 a 10 cenas, 45 a 55 s): gancho (a pergunta do jeito que se busca) → "muita gente pensa assim" (papel + selo) → "a lei diz"
  (com `src` = artigo) → o que a pessoa pode ter/precisa fazer (CAT, estabilidade, indenização, provas) → "guarde as provas" (papel) → fecho chamando para o WhatsApp.
- **Conteúdo (pedido do titular, 26/11/2026):** a especialidade é defender o trabalhador em ACIDENTE DE TRABALHO e DOENÇA OCUPACIONAL.
  NÃO fale de INSS nem de benefícios previdenciários (B91, B31, auxílio-doença, auxílio-acidente, perícia do INSS). Fale de: o que é acidente/doença do trabalho,
  CAT, estabilidade de 12 meses, indenização (danos morais e materiais), deveres da empresa, provas, prazos. Alterne acidente e doença, como sempre.
  Tema escolhido pelo que o trabalhador mais precisa saber e mais pesquisa (pode repetir assunto já tratado no feed). Linguagem simples,
  nuances ("pode", "depende do caso"), sem promessa de resultado e sem valores.
- **Voz:** uma só, `"voz": "mulher"` no topo do spec, frases como fala de verdade (curtas, "Pois saiba que...", "Só que..."). Gere com
  `REELS_VOZ_EXAG=0.5 REELS_VOZ_CFG=0.5` (mais natural; use os MESMOS valores na prévia e no vídeo final, senão a narração é refeita). Vozes reais só depois da aprovação do titular (seção Narração).
- **Visual (não mudar sem o titular pedir):** cores #0f1624, #daa843 e #fbf8f2, títulos Playfair Display 800, texto Montserrat, margens de 150 px,
  selo "JB · Direito do Acidentado" no topo, "@jacksonbueno.adv" e "jacksonbueno.adv.br" no rodapé. Fotos de banco sempre em preto e branco.
  Clipe com texto legível de placa/letreiro estrangeiro (ex.: `onibus_corredor`) não serve para capa.
- **Gerar:**
  ```
  cd ferramentas && npm i -s @fontsource/montserrat @fontsource/playfair-display && cd ..
  REELS_VOZ_EXAG=0.5 REELS_VOZ_CFG=0.5 python3 ferramentas/reels/estilo_historia.py reels/<data>/spec.json reels/<data> --preview
  REELS_VOZ_EXAG=0.5 REELS_VOZ_CFG=0.5 python3 ferramentas/reels/estilo_historia.py reels/<data>/spec.json reels/<data>
  ```
  Confira com Read a `capa.jpg` (sem legenda por cima), o `story.jpg` e os quadros de `preview/` (título inteiro, nada nas margens, sem texto estrangeiro legível).
  No log, cada frase mostra "voz ... tentativa": se uma palavra importante continuar errada, troque por sinônimo e gere de novo. Apague `preview/` antes do commit.
  O script cria `reel.mp4`, `capa.jpg`, `story.jpg` (já no estilo da marca) e `legenda.txt` (do campo `"legenda"`). Publicação, comentário e story: iguais às seções 6 e seguintes.

## Padrão visual aprovado pelo titular (12/11/2026) — não mudar sem ele pedir
- **Respiro nas laterais:** nenhum elemento inserido (cartões, faixas, títulos, listas, checklist, caixa do site, selo, etiquetas) chega a menos de 150 px das bordas (`MX = 150` em `reels.py`).
- **Elementos discretos, não gigantes:** títulos de impacto com no máximo ~104 px de fonte (capa e gancho), ~76 px nos cartões e frases de destaque. Não aumente esses tamanhos; se um texto não couber, encurte ou quebre em duas linhas.
- **Legendas animadas:** o tamanho atual (54 px, largura total) está aprovado — não mexer.
- **Capa:** vídeo de banco em destaque (caminhão, máquina, situação) e a foto do titular só no selo redondo pequeno à direita; "DOENÇA DO TRABALHO" (ou a frase equivalente) no tamanho moderado do padrão, nunca de borda a borda.
- **Contraste (pedido do titular, 18/11/2026):** texto nunca solto sobre vídeo claro. O título do gancho fica num painel
  escuro sólido com borda âmbar (já automático no `reels.py`). Ao conferir as prévias, reprove qualquer texto "perdido",
  sem contraste com o fundo ou com cara de amador; se o vídeo for muito claro (camisa branca, céu, parede clara), troque o clipe.
- Ao conferir as prévias, reprove qualquer quadro em que algo encoste nas laterais ou pareça grande demais.

## Narração (orientação do titular de 12/11/2026, até ele mudar; vale para o formato painel — a história usa uma voz só, veja acima)
- Use **duas vozes sintéticas, uma mulher e um homem** — nunca a voz do titular.
- No spec: `"voz": "dupla"` no topo e, em cada cena, `"voz": "mulher"` ou `"voz": "homem"`, montando um bate-papo:
  a mulher costuma puxar o assunto (gancho, perguntas, situações do dia a dia, "o que fazer") e o homem responde/explica
  (resposta da capa, direitos, encerramento com o site). Evite a mesma voz em mais de 2 cenas seguidas.
- **Voz humanizada (pedido do titular, 14/11/2026):** escreva as falas como conversa de verdade — frases curtas, "pra", "tá",
  "olha só", "pois é", "então faz assim", perguntas diretas. O `reels.py` já usa os ajustes que deixam a voz menos robótica
  (sem mudança de tom, mais expressividade, sem aceleração, voz masculina nova); não volte aos valores antigos.
- Cada frase é conferida automaticamente por transcrição e refeita se sair errada (ver log "voz ... tentativa").
  Se no log uma palavra importante continuar errada depois das tentativas, troque a palavra por um sinônimo simples e gere de novo.
- **Vozes reais autorizadas (decisão do titular, 18/11/2026):** a voz atual soa metalizada. Um homem e uma mulher vão gravar
  amostras na pasta "Vozes Reels" do Google Drive. Use-as SÓ depois que `ferramentas/reels/voz/README.md` registrar
  "aprovadas pelo titular em <data>". Aí, baixe as duas para /tmp (nunca para o repositório, que é público) e gere com
  `REELS_VOZ_MULHER_REF=/tmp/... REELS_VOZ_HOMEM_REF=/tmp/...`. Se já estiverem no Drive mas ainda sem aprovação, use as vozes
  antigas e acrescente à notificação final "(vozes novas no Drive aguardando sua aprovação: me peça a amostra)".
- A narração com essas vozes leva ~10 min no total (modelo roda em CPU). A primeira execução instala o modelo (~3 GB).

## 1. Tema (sempre o nicho)
- Sempre **acidente de trabalho** ou **doença ocupacional**. Alterne: se o último Reels (pasta `reels/`) foi de doença, faça acidente, e vice-versa.
- Não repita o tema dos últimos 8 Reels.
- Escolha pelo que as pessoas **perguntam e buscam**: veja `dados/pautas_search_console.md` e faça 2–3 WebSearch para ver como a pergunta aparece no Google ("dor nas costas pode ser doença do trabalho", "formigamento na mão é LER", "zumbido no ouvido trabalho barulho", "depressão por causa do trabalho tem direito", "acidente no caminho do trabalho", "machucou a mão na máquina", "caí no trabalho e agora"...).
- Doença ocupacional: fale com as palavras do povo — **dor, dor nas costas, dor no ombro, dor no punho, formigamento, dormência, mão inchada, barulho, zumbido, surdez, cansaço, insônia, depressão, ansiedade, crise de pânico, burnout, falta de ar, alergia na pele**. Use o nome técnico só como apoio ("LER", "hérnia de disco").
- Acidente: queda, corte, máquina que prendeu a mão, choque, acidente de moto/carro no trajeto, acidente com caminhão, esmagamento, queimadura.
- Público: trabalhador comum (motorista, operador de máquina, pedreiro, auxiliar de produção, enfermagem, telemarketing, caixa...). De vez em quando, caminhoneiros.

## 2. Verdade
Toda afirmação jurídica precisa estar certa. Confirme em fonte primária (planalto.gov.br, gov.br/inss, tst.jus.br, stf.jus.br) antes de usar.
Base usual: Lei 8.213/91 arts. 19, 20, 21 (doença do trabalho, concausa, acidente de trajeto) e 118 (estabilidade de 12 meses); 22 (CAT);
art. 86 (auxílio-acidente); Lei 8.036/90 art. 15 §5º (FGTS no afastamento); Tema 932 do STF (responsabilidade objetiva em atividade de risco);
Portaria GM/MS 1.999/2023 (lista de doenças relacionadas ao trabalho, inclui ansiedade, depressão e burnout).

## 3. Roteiro (spec.json)
Crie `reels/<AAAA-MM-DD>/spec.json` seguindo o modelo `reels/2026-11-12/spec.json` (os tipos de cena e campos estão no cabeçalho de `ferramentas/reels/reels.py`).
- 45 a 60 s, 9 a 12 cenas. Frases curtas e faladas ("Você sente formigamento na mão?"), nada de termos difíceis.
- Estrutura que funciona:
  1. `hook` (0–3 s): vídeo de dor/situação + pergunta gigante que a pessoa se faz ("FORMIGAMENTO NA MÃO?", "CAIU NO TRABALHO?").
  2. `cover`: a resposta curta que gera curiosidade ("pode ser DOENÇA DO TRABALHO"). **Regra da capa: vídeo de banco em destaque (caminhão, máquina, situação) e a foto do titular só no selo redondo menor** (`badge`). O último quadro desta cena vira `capa.jpg`.
  3. `montage`: 3 situações do dia a dia que causam o problema.
  4. 3–4 `card`: sintomas, doenças ou tipos de acidente, com emoji.
  5. `statement`: o ponto que surpreende e faz compartilhar ("não precisa ser a única causa", "acidente no caminho também conta", "mesmo sem CAT você pode...").
  6. `list`: direitos (B91, 12 meses de estabilidade, FGTS, indenização, auxílio-acidente...).
  7. `check`: o que fazer agora (médico/exames, CAT, guardar provas...).
  8. `cta` (pedido do titular, 14/11/2026): **chamar para o WhatsApp, não para o site**. Fala: "Quer entender o seu caso? Me chama no
     WhatsApp, o contato tá na bio. E manda este vídeo pra <quem precisa ver>." Campos: `"site": "WhatsApp: contato na bio"`,
     `"key_site": "WhatsApp"`, `"key_button": "manda"`, `"button": "Envie pra <quem precisa ver>"`.
- Clipes: veja a seção "Vídeos" logo abaixo. Faça a busca de clipes ANTES de escrever o spec.
- `key` = palavra do texto narrado no momento em que a animação deve aparecer.
- Não esqueça `"voz": "dupla"` no topo e `"voz"` em cada cena (ver "Narração").

## 3.1 Vídeos — sem repetir (pedido do titular, 14/11/2026)
- **Regra (atualizada pelo titular em 14/11/2026):** nenhum clipe aparece duas vezes no mesmo Reels, e um clipe só pode voltar
  **90 dias (cerca de 3 meses) depois do último uso** (o fundo desfocado padrão dos cartões não conta). O `reels.py` confere isso sozinho e para com erro se a regra for quebrada.
- **Busca antes de cada Reels (obrigatória):**
  1. Liste as cenas que precisam de vídeo (gancho, capa, 3 da montagem; `bg_clip` dos cartões se quiser variar) e o que cada uma deve mostrar,
     de acordo com o tema (moto, trânsito, fábrica, obra, escritório, mãos, ombro, barulho, hospital...).
  2. Veja no `ferramentas/reels/stock/README.md` o que já existe e não foi usado nos últimos 90 dias
     (`grep -o '"clip": "[a-z_]*"' reels/*/spec.json` mostra o histórico).
  3. Para o que faltar (ou se o clipe disponível não combinar bem com o tema), busque no Pexels com WebSearch, termos em inglês:
     `site:pexels.com/video motorcycle traffic vertical`, `site:pexels.com/video factory worker machine`, `... back pain`, `... construction worker`.
     Prefira vídeos verticais, sem marca d'água, sem logotipo de empresa em destaque e sem acidente explícito/sangue.
  4. Baixe e registre cada um: `python3 ferramentas/reels/baixar_clip.py <link do Pexels> <nome_do_clipe> "<o que mostra>" "<bom para>"`.
     Abra com Read o quadro `stock/_conferir_<nome>.jpg`; se não servir, apague o .mp4 e a linha do README. Apague os `_conferir_*.jpg` antes do commit.
  5. Aproveite e guarde mais 5 a 8 clipes do nicho para os próximos Reels: com 2 Reels por semana e a janela de 90 dias,
     o banco precisa de pelo menos ~150 clipes para nunca faltar. Commit dos clipes novos junto com o Reels.
- **Se a busca ou o download falharem** (domínio bloqueado nesta sessão): use só clipes do banco, sem repetir dentro do Reels.
  Se não houver clipes inéditos suficientes, gere com `--permitir-repetidos` e acrescente à notificação final
  "(vídeos repetidos: não consegui baixar clipes novos — liberar pexels.com nas configurações)".

> **Ordem do titular (16/12/2026): não repetir vídeos.** Antes de cada Reels, confira quantos clipes do banco não foram usados nos últimos 90 dias.
> Se não houver um inédito e ligado à fala para CADA cena, busque clipes novos ANTES de escrever o spec (não use `--permitir-repetidos` sem tentar).
> Como buscar (funciona): no navegador integrado, abra `https://www.pexels.com/search/videos/<termo em inglês>/?orientation=portrait`;
> pelo `javascript_tool`, leia o JSON `__NEXT_DATA__` da página e pegue os links `video_files` 720x1280 (`videos.pexels.com/video-files/...mp4`).
> Depois, `python3 ferramentas/reels/baixar_clip.py <link .mp4> <nome> "<mostra>" "<bom para>"` (videos.pexels.com é acessível daqui; www.pexels.com não).
> Confira o quadro (sem marca, texto estrangeiro ou cena chocante), apague os `_conferir_*.jpg` e faça commit. Meta: banco com 150 clipes ou mais.

## 4. Legenda (copy)
Curta, fácil de ler, com ícones e hashtags. Modelo:
```
<emoji> <pergunta/gancho com a palavra que as pessoas buscam>!

<1–2 frases simples explicando> <emoji>

⚠️ <lista curta com emojis>
...

✅ <o ponto principal>

Você pode ter direito a:
➡️ ...

👉 Me chama no WhatsApp: o contato está no link da bio. Me conta o seu caso que eu te digo o que fazer.
📲 Manda pra quem precisa ver.
🌐 jacksonbueno.adv.br
👨‍⚖️ Dr. Jackson Bueno · Advogado de acidente de trabalho e doença ocupacional · OAB/MG 211.217

#acidentedetrabalho #doencaocupacional #advogadoacidentedetrabalho #<3 a 5 hashtags específicas em português>
```
Coloque a legenda no campo `"legenda"` do spec.

## 5. Gerar e conferir
```
cd ferramentas && npm i -s @fontsource/montserrat && cd ..
python3 ferramentas/reels/reels.py reels/<data>/spec.json reels/<data> --preview
```
Abra com Read `reels/<data>/capa.jpg`, `story.jpg` e cada quadro de `reels/<data>/preview/`: texto inteiro na tela, nada cortado, português correto, rosto do titular sem texto por cima, e o padrão visual acima respeitado (margens de respiro, elementos discretos). Corrija o spec e repita se preciso. Depois:
```
python3 ferramentas/reels/reels.py reels/<data>/spec.json reels/<data>
```
Apague `reels/<data>/preview/` antes do commit (não versionar).

## 6. Publicar (12h)
1. Commit (autor "Claude", noreply@anthropic.com) e push para main de `reel.mp4`, `capa.jpg`, `story.jpg`, `legenda.txt`, `spec.json`.
2. Confirme com curl que `https://raw.githubusercontent.com/jacksonbuenoadv-gif/instagram-midia/main/reels/<data>/reel.mp4` e `.../capa.jpg` respondem 200.
3. Espere até 12:00 (America/Sao_Paulo) se ainda não for a hora.
4. Windsor `execute_action`: connector `instagram`, account `17841443412861408`, action `create_video_post`,
   params `{"video_url": "<link do reel.mp4>", "cover_url": "<link da capa.jpg>", "caption": "<legenda.txt>", "share_to_feed": true}`.
   Se o Instagram recusar o link do raw.githubusercontent, tente o mesmo arquivo por `https://cdn.jsdelivr.net/gh/jacksonbuenoadv-gif/instagram-midia@main/reels/<data>/reel.mp4`.
5. Grave `reels/<data>/publicado.txt` com o media id e o horário, commit e push. Envie PushNotification "Reels publicado: <tema>".
6. O `story.jpg` fica no repositório para a tarefa das 18h.

Se algo falhar: envie `reel.mp4`, `capa.jpg` e `legenda.txt` com SendUserFile e PushNotification "Reels pronto, mas não publicado (<motivo curto>)".

## PADRÃO VISUAL V4 (ordem do titular, 02/01/2027) — vale para TODOS os vídeos, stories e capas
- Mantém a identidade do escritório: azul-marinho + dourado, foto do Dr. Jackson, cabeçalho "JACKSON BUENO ADVOGADOS", tela final com WhatsApp. Só pequenas variações.
- CAPA: identidade antiga melhorada (centrada; etiqueta dourada "DR. JACKSON BUENO · ADVOGADO"; título grande; caixa dourada; "trabalhador, essa é para você"). NÃO copiar capas do Bernardo Duca. Minimalista, contraste alto, simétrica.
- DINÂMICA INTERNA do vídeo (inspirada no @bernardoduca): clipe em tela cheia escurecido com degradê azul-marinho, fonte condensada (Anton) em maiúsculas, alinhada à esquerda, UMA palavra dourada por bloco, barrinha dourada, número grande nos passos, frase do gancho dividida em cima/embaixo, entrada linha a linha.
- Motor: `ferramentas/cinema/duca_video.py` (lê `voz.wav` + `fonte/plano.json`; `--folha`, `--capa`, padrão renderiza). Depois: `ferramentas/serie/scripts/mix.py <trilha>` e loudnorm -14 LUFS.
- Roteiro, voz, clipes e regras de prazo/SEO/GEO não mudam: só o visual.

### Detalhes aprovados do PADRÃO V4 (titular, 02/01/2027: "Perfeito, adote como regra universal dos reels")
- CABEÇALHO: versão completa (marca + categoria + linha fina) só nos ~3 s iniciais; some no meio; volta em versão discreta (quadradinho dourado + "JACKSON BUENO ADVOGADOS", pequeno, sem linha) ~3 s antes da tela final.
- TELA FINAL (moderna, mesmos elementos): fundo azul-marinho com degradê, "JB" em quadrado dourado, JACKSON BUENO (branco) + ADVOGADOS (dourado) em Anton grande à esquerda, barrinha dourada, "ACIDENTE DE TRABALHO · BH/MG E TODO O BRASIL", "PRÓXIMO VÍDEO: <dia>, <hora>", botão verde "CHAMA NO WHATSAPP (31) 99979-2020", jacksonbueno.adv.br.
- CAPA: identidade do escritório (centrada, etiqueta dourada, título grande, caixa dourada). Nunca copiar capas de terceiros.
- Vale para todo Reels novo (série e tradicional); o motor é `ferramentas/cinema/duca_video.py`. Reels antigos não precisam ser refeitos.
