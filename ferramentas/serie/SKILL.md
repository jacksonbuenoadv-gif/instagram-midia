---
name: video-personagem-jackson-bueno
description: Use quando o Dr. Jackson Bueno mandar um post do Instagram, um artigo do site ou um tema e pedir um Reels animado com personagens (série "Casos do Dr. Jackson"), com o personagem dele, narração, capa padrão e legenda.
---

# Série "Casos do Dr. Jackson": Reels animado com personagens

Vídeo vertical 1080x1920, 60 a 100 s, em estilo "bonequinho 3D" desenhado em código: o personagem do Dr. Jackson explica um caso de um trabalhador, na identidade visual do feed (@jacksonbueno.adv). O titular só manda o post, o artigo ou o tema, e você entrega vídeo, capa e legenda prontos.

Modelos aprovados: `exemplos/capa_ep01.jpg`, `exemplos/capa_ep02.jpg` e `exemplos/quadro_ep02.jpg`. Antes de começar, abra-os com Read. O modelo de cenas mais completo é `exemplos/ep02_cenas_completo.py` (EP02, "Me machuquei no trabalho. Quem paga?", refeito em 08/12/2026 a pedido do titular).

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

## Versão 2 (09/12/2026): TELA CHEIA, voz Gemini "Fola" e CTA qualificado (vale no lugar do que diz o contrário abaixo)
Pedido do titular: vídeo em **tela cheia** (sem o "quadrado"/palco), **mais animação**, **CTA que faça a pessoa chamar** e **capa que fale por si**. Salvar tudo na pasta `ANIMACAO` (`C:\Users\Jackson Bueno\Documents\Jackson Bueno Advogados Projetos\VIDEOS\ANIMACAO`) sem perguntar, com `device_commit_files`.
- **Vozes intercaladas (regra do titular, 09/12/2026):** os episódios alternam voz feminina e masculina. Ímpares (EP01, EP03…) = feminina **Fola**; pares (EP02, EP04…) = masculina **Daro** ("Confident and clear · Low pitch"). No AI Studio: painel direito → Speaker settings → escolher a voz (filtro Gender: Masculine/Feminine; deixe Language em "All languages", o filtro Portuguese esconde as vozes). Arquivos de voz: `epNN_voz_fola.wav` / `epNN_voz_daro.wav`.
- **Voz:** Google AI Studio (https://aistudio.google.com/generate-speech, conta jacksonbueno.adv@gmail.com), modelo Gemini Flash TTS, voz **Fola**. Use o navegador embutido: cole o `falado.txt` (uma fala por linha, com siglas por extenso: RH "érre agá", CAT "Cate", EPI "é pê í", INSS "I N S S", B91 "bê noventa e um", B31 "bê trinta e um", FGTS "F G T S", SAMU "Samu", SUS "Sus") na caixa de texto via `document.execCommand('insertText')` + evento `input`, rode com Ctrl+Enter, **espere o player mostrar a duração nova** (se baixar antes, vem o áudio anterior) e clique no ícone de download do player (por clique de coordenada; o `javascript` não consegue). O WAV cai direto na pasta `ANIMACAO` (`$HOME/mnt/ANIMACAO` no `device_bash`): renomeie para `epNN_voz_fola.wav` e traga com `device_stage_files`. Roteiro de 280–300 palavras = ~95 s. Se o titular não tiver a conta logada, o Chatterbox (`scripts/voz.py`) continua como reserva.
- **Uma narração só por episódio:** `scripts/split.py <pasta do episódio>` (precisa de `voz.wav` + `linhas.json`) alinha as palavras com faster-whisper e fatia o áudio por fala (corte no meio da pausa), gerando `audio/bNN.wav` e `beats.json`. Confira o "casados X de Y" (esperado >85%); se vier baixo, o áudio baixado não é o do roteiro.
- **Tela cheia + animação:** `scripts/full.py` troca o palco por cena em 1080x1920 com câmera (zoom lento), tremida em impactos (`SHKE`), partículas douradas, degradês escuros no topo/base para o texto, cabeçalho e rodapé da marca, legenda com contorno e empurrão lateral entre cenas. Personagens entram deslizando (`jbs`) e gesticulam com a fala. Modelos completos: `exemplos/ep01_quempaga_tela_cheia.py` e `exemplos/ep02_trajeto_tela_cheia.py` (copiam `cab.py`+`full.py`+`props.py` da pasta `scripts/`; rode dentro da pasta do episódio: `python3 ep0N.py`, depois `python3 mix.py reels-<tema>`). `--preview` gera quadros em `prev/`.
- **Numeração dos episódios:** EP01 = "Me machuquei no trabalho. Quem paga?"; EP02 = "Acidente de trajeto". Os próximos seguem em sequência.
- **Final em separado:** depois da cena de CTA, uma cena de encerramento só com a marca (selo JB, "Jackson Bueno Advogados", "Direito do Acidentado", OAB/MG 211.217, site), 3 s, com fade in e fade out para preto (`outro()` nos exemplos). Não misturar a marca com a cena do CTA.
- **Sem cabeçalho no vídeo:** não desenhe o selo JB, o nome "Jackson Bueno Advogados" nem a frase "Direito do Acidentado" no topo das cenas (poluído). Só o rodapé discreto (@ e site). A marca aparece **grande na cena final** (selo JB + nome + "Direito do Acidentado · OAB/MG 211.217").
- **Pronúncia:** CAT é falada "Cáti" (no `falado.txt` escreva "Cáti"; na legenda da tela continua "CAT"; vale para TODOS os episódios, sempre). `split.py` já mapeia CAT→Cate. Depois de baixar o áudio, confira que a CAT não saiu soletrada; se saiu, troque a grafia falada (ex.: "Káti") e gere de novo.
- **CTA qualificado (última cena):** título "Isso aconteceu *com você?*" ou "Sua saúde *vem primeiro.*", faixa vermelha "NÃO ASSINE NADA antes de falar com um advogado", balões de WhatsApp ("Conte a sua história", "Orientação sobre o seu caso", "Online em todo o Brasil"), botão verde pulsando "Fale com o escritório" e "Link no perfil". Não prometer "grátis"; o site diz "receba uma orientação sobre o seu caso".
- **Capa PADRÃO (aprovada pelo titular em 09/12/2026, vale para todos os vídeos):** `scripts/capa3.py`, opção A, modelo em `exemplos/Capa EP01 quem paga.jpg`: cena do tema em tela cheia com degradê escuro no topo e na base; etiqueta pequena dourada "CASOS DO DR. JACKSON · EP. NN"; linha 1 em MAIÚSCULAS Montserrat 900 branca com contorno preto grosso; linha 2 (a pergunta/palavra-chave) em MAIÚSCULAS 900 azul-marinho sobre faixa amarela (255,196,30) arredondada; só o site embaixo. Nada além disso (sem pílulas, cartões, botão, OAB). Uso: `capa(out, ep, l1, l2, "A")` em `capa3.py` (ajuste `cena()` para o tema).
- Arquivos de saída: `Reels EPNN <tema> - tela cheia.mp4`, `Capa EPNN <tema>.jpg`, `Legenda EPNN <tema>.txt`.

## Orientações do titular (08/12/2026)
- **Use o post ou o artigo em sua totalidade:** a tese, todas as informações técnicas e jurídicas e todos os artigos citados. Cada slide ou seção vira pelo menos uma cena. Não resuma a ponto de perder conteúdo; o vídeo pode ter de 60 a 90 s.
- **É um Reels, não um carrossel:** sem numeração de slide ("01/08") e sem "Arraste". O post é só a fundamentação. O objetivo é atrair e prender quem assiste, então você pode inserir o que achar necessário (gancho, situações, efeitos, exemplos).
- **Mais ilustrado, com acidentes do dia a dia:** cada ponto deve ter uma situação desenhada, não só cartões. Logo depois do gancho, faça uma sequência "Acontece todo dia" com 3 a 4 acidentes comuns ligados ao tema (queda da escada, mão presa na máquina, escorregão no piso molhado, coluna travada com peso, moto, caminhão, eletricista, assalto, LER no computador...), com rótulo no alto do palco. Para atividade de risco, mostre trabalhos de risco (caminhão na estrada, eletricista no poste). Remédios: hospital e médica. Provas: checklist com ícones. CAT: documento + calendário com o prazo.
- Objetos prontos em `scripts/props.py`: escada, caixa, placa de piso molhado, caminhão, poste, prédio com placa (INSS, HOSPITAL), médica, raio de dor, faíscas. Crie outros no mesmo estilo (formas simples com `part()`, sombreado 3D).

## Regras fixas (não mudar sem o titular pedir)

**Estrutura de cada vídeo (10 a 14 cenas, 60–90 s)**
1. **Gancho (0–4 s):** a pergunta exatamente como o trabalhador digita no Google, com o problema mostrado na cena (trabalhador ferido, moto caída, dinheiro ou remédio com "?").
2. **Acontece todo dia:** sequência de 3–4 acidentes do dia a dia ilustrados (ver orientações acima).
3. **História:** um trabalhador com nome comum (João, Carlos, Maria...) passa pelo problema. A empresa ou o RH dá a versão errada ou incompleta, em fala curta com voz feminina e balão na tela.
4. **Virada:** o personagem do Dr. Jackson explica a regra, com a base legal na tela (linha dourada pequena, `src`).
5. **Todos os pontos do post/artigo:** cartões que aparecem quando a palavra é falada (✓ verde = direito/ok, ✗ vermelho = falha da empresa).
6. **Guarde as provas:** checklist.
7. **CTA:** "Ficou com dúvida? / Aconteceu com você? Fala com o meu escritório pelo WhatsApp. O link tá no perfil." Na tela, botão verde "Fale com o escritório" e "Link no perfil · atendimento em todo o Brasil".

**Identidade visual (igual ao feed)**
- Fundo azul-toga #0f1624 em degradê, com dourado #daa843 e pergaminho #fbf8f2.
- Títulos em Playfair Display 800 com a palavra-chave em *itálico dourado*. Texto e legendas em Montserrat.
- No topo, o selo "JB" + "Jackson Bueno Advogados / DIREITO DO ACIDENTADO" (sem numeração de slides).
- Kicker em pílula de contorno dourado acima do título.
- A cena fica num "palco" com cantos arredondados e moldura dourada.
- Rodapé: "@jacksonbueno.adv" discreto em cinza à esquerda e "jacksonbueno.adv.br" em dourado à direita.
- Legendas palavra a palavra embaixo do palco, brancas, com a palavra falada em dourado.

**Personagens (`scripts/toon.py`)**
- `jackson`: pele morena, cabelo crespo volumoso, óculos redondos marrons, terno azul-marinho, camisa escura e gravata vermelha. É sempre o advogado que explica e faz o CTA.
- Trabalhadores: `carlos` (uniforme azul) e `joao` (capacete amarelo, colete laranja).
- `rh`: moça do RH.
- Expressões em `mood`: neutro, triste, dor, firme, bravo. Também há `sling=True` (tipoia), `mouth` (sincronizada com a voz), braços e pernas.
- Para novos tipos (motorista, enfermeira, mineiro, motoboy), acrescente em `Char.__init__`.
- Nunca use foto de terceiros nem imagem gerada por IA. Tudo é desenhado em código.

**Capa padrão da série (`scripts/capa.py`)**
- Selo dourado "CASOS DO DR. JACKSON · EP. NN" (numeração seguida: EP01 = acidente de trajeto, EP02 = quem paga; veja o maior EP em `reels/` do repositório ou pergunte).
- Abaixo, a pergunta grande centralizada com o itálico dourado.
- No palco, o problema à esquerda e o Dr. Jackson à direita.
- Botão verde "▶ ASSISTA ATÉ O FIM". Tudo dentro da área 3:4 (y 240–1680), que é a que aparece na grade.
- A cena da capa deve mostrar o tema sem leitura. Crie uma função em `CENAS` para cada tema novo (ex.: dor nas costas = trabalhador curvado carregando caixa + raio vermelho nas costas; burnout = trabalhador com nuvem escura e pilha de papéis).

**Voz:** vozes sintéticas do `reels.py` (Chatterbox, grátis e natural).
- "homem" é o Dr. Jackson e narra quase tudo. "mulher" faz o RH, a empresa ou a trabalhadora.
- Sempre `REELS_VOZ_EXAG=0.5 REELS_VOZ_CFG=0.5`.
- Siglas: "RH" já é convertido para "érre agá" no `voz.py`. Para sigla nova, acrescente em `FALADO`.
- No log, confira cada "tentativa". Se uma palavra sair errada, troque por sinônimo ou escreva por extenso ("quinze", "décimo sexto").

**Conteúdo**
- Linguagem do povo e frases curtas de fala.
- Toda afirmação jurídica tem que ser verdadeira e com o artigo certo.
- Use "pode", "em regra" e "depende do caso", sem promessa de resultado e sem valores.
- Se a base for um post ou artigo do titular, siga o que ele já escreveu.
- O título e a 1ª linha da legenda seguem a skill `seo-geo-jackson-bueno` (problema nas palavras do trabalhador).

## Passo a passo

1. **Material.** Clone o repositório `jacksonbuenoadv-gif/instagram-midia` em `/home/claude/instagram-midia` (add_repo) e instale as fontes: `cd ferramentas && npm i -s @fontsource/montserrat @fontsource/playfair-display`.
   - **Post do Instagram:** procure em `posts/*/spec.json` com `grep -ril "<trecho>" posts`. Se não achar, abra o link no navegador embutido e leia legenda e slides.
   - **Artigo do site:** abra no navegador embutido e use get_page_text (o WebFetch costuma recusar).
2. **Roteiro.** Crie a pasta do episódio (ex.: `/home/claude/epNN`) com:
   - `linhas.json`: `[["homem"|"mulher", "fala"], ...]`, uma fala por cena, 45–60 s no total;
   - a lista de cenas: título com `*itálico*`, kicker, cartões e palavra-gatilho de cada cartão, e `src`.
3. **Voz.** Rode `python3 <skill>/scripts/voz.py` em segundo plano. Na primeira vez, ele instala torch e o Chatterbox, use `pip install torch torchaudio` sem índice extra; depois são ~1–2 min por fala. Enquanto isso, monte as cenas.
4. **Cenas.** Copie `exemplos/ep02_cenas_completo.py` para a pasta do episódio (ele carrega `scripts/cabecalho.py`, `motor.py`, `toon.py` e `props.py`; ajuste `SKILL_SCRIPTS` se a skill estiver em outro caminho) e troque as funções `S0..Sn`, `SCENES`, `TAIL` e os eventos de som em `build()`. `scripts/modelo_episodio.py` é a versão curta, só com cartões.
   - Cenários prontos em `motor.py` / `modelo_episodio.py`: `FAC` (fábrica com máquina), `RH_BG` + mesa (sala do RH), `JBO`/`JBO0` (escritório do Dr. Jackson), `street(t)` (rua com prédios, ver `exemplos/ep01_cenas_estilo_claro.py`) e `MOTO`.
   - Elementos: `title`, `btile` (cartão), `bubble` (balão), `stamp` (carimbo "ERRADO!"), `burst` ("PÁ!"), `calendar`, `src`.
   - Para testar antes da voz, gere um `beats.json` falso (tempos proporcionais ao texto) e rode `python3 <arquivo de cenas>.py --preview`. Abra os quadros de `prev/` com Read (monte uma grade): nada cortado, nada encostando na moldura, cartões sem cobrir rostos.
5. **Sincronia.** Com as vozes prontas, rode `python3 <skill>/scripts/legendas_tempo.py`. Ele gera o `beats.json` com tempos reais por palavra (faster-whisper); boca e cartões seguem a fala.
6. **Vídeo.** Rode `python3 <arquivo de cenas>.py`, depois `python3 <skill>/scripts/mix.py reels-<tema>` (trilha original de `ferramentas/trilha.py` + efeitos + voz). A saída fica em `out/reel.mp4`. Confira 4 quadros com ffmpeg e o volume (volumedetect, pico perto de -1 dB).
7. **Capa.** `python3 <skill>/scripts/capa.py "Capa EPNN <tema>.jpg" NN "Pergunta com *palavra-chave*?" <cena>`. Crie a cena em `CENAS` se for tema novo.
8. **Legenda.** Siga a regra de legenda da skill `reels-jackson-bueno`:
   - 1ª linha = pergunta como se pesquisa;
   - resposta direta com base legal;
   - itens com ícones;
   - CTA do WhatsApp;
   - `🌐 jacksonbueno.adv.br`;
   - `👨‍⚖️ Dr. Jackson Bueno · Advogado de acidente de trabalho e doença ocupacional · OAB/MG 211.217`;
   - `📍 Belo Horizonte/MG · atendimento em todo o Brasil`;
   - 4 a 7 hashtags com `#advogadoacidentedetrabalho`.
9. **Entrega.** Envie com SendUserFile o vídeo `Reels EPNN <tema>.mp4`, a `Capa EPNN <tema>.jpg` e a `Legenda EPNN <tema>.txt`.
10. **Publicação.** Só publique quando o titular pedir na conversa. Siga o fluxo da skill `reels-jackson-bueno` (Windsor, `create_video_post` com `cover_url` da capa, story de aviso e primeiro comentário). Antes, copie a pasta do episódio para `reels/AAAA-MM-DD/` no repositório.

## Modelo
Na regra de modelos do titular, esta skill roda no Sonnet: é produção a partir de conteúdo já revisado. Só avise para trocar para o Opus se o roteiro trouxer tese nova ou controvertida.

## Regra dos prazos (30/12/2026)
Nunca falar nem escrever "prazo máximo de 2 anos". Na narração, sem número: existe prazo na Justiça e, se passar, pode-se perder o direito. Na legenda, número só como "regra geral" com "há exceções". Ver `VISIBILIDADE.md`.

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
