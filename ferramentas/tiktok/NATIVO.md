# Vídeo NATIVO do TikTok @jacksonbueno.adv (pedido do titular, 31/12/2026)

> Objetivo: **ganhar seguidores no TikTok**. Em 31/12/2026 a conta tinha 4 seguidores, 1,6 mil visualizações por semana
> (98,9% vindas do "Para você") e só 2 visitas ao perfil. Os conteúdos repostados do Instagram (carrosséis e legendas longas)
> informam, mas não fazem ninguém seguir. Este vídeo é feito **para o TikTok**, em paralelo à repostagem do Instagram
> (tarefa "TikTok · Repostar do IG"), que continua.
>
> Vale junto com `VISIBILIDADE.md` (raiz) e com as regras de `ferramentas/reels/COMO_FAZER.md` que tratam de **verdade jurídica,
> REGRA DOS PRAZOS, voz do AI Studio (proibida voz Chatterbox/Piper), pronúncia "Cáti" e regra dos 90 dias dos clipes**.
> Neste guia mudam o formato, a duração, o gancho, o fim e a legenda.

## O que mais rendeu no TikTok (analytics de 31/12/2026, 7 dias)
1. Vídeo "Caiu de moto indo para o trabalho" (Reels padrão cinema, 01:47): 387 visualizações. Vídeo rende mais que carrossel.
2. "Me acidentei sem carteira assinada": 296.  3. Queimadura no trabalho: 92.  4. Choque elétrico: 83.  5. Dor no pescoço/cervicalgia: 83.
Termos buscados que trouxeram gente: "dolor pulmonar por silicosis", "acidente em contrato", "doença ocupacional no joelho".
Atualize esta seção com os números de `tiktok/nativo/desempenho.md`.

## Formato (não negociar)
- **Vertical 1080x1920, 15 a 35 s** (ideal 20 a 28 s). Curto = mais gente assiste até o fim = o TikTok entrega mais.
- **Gancho no quadro 0 e na primeira fala (até 1,5 s):** a frase que faz parar, nas palavras do trabalhador. Modelos:
  - "A empresa disse que ___? **ERRADO.**"  · "Se você ___, **não peça demissão** antes de ver isso."
  - "3 sinais de que a sua dor **é do trabalho**." · "Caiu de moto indo trabalhar? Escuta."
  - "Mito ou verdade: ___?" · "O que ninguém te conta quando você ___."
- **Corte a cada 1 a 2,5 s**, clipe em tela cheia ligado à fala (`ferramentas/reels/stock/`, ver README), zoom lento, um texto por vez
  no centro, 2 a 4 palavras por bloco, palavra-chave em dourado. Modelo de código: `ferramentas/cinema/amostra_video_real.py`
  (e `lista_2027.py` para listas numeradas). Sem selo, pílula ou cartão empilhado. "@jacksonbueno.adv" discreto no rodapé.
- **Fim que faz seguir (último 1,5 a 3 s):** fala e tela "**Siga para a parte 2**" (ou "Siga: amanhã tem a parte 2", "Siga para não perder o próximo").
  Nada de chamar para o WhatsApp dentro do vídeo: o pedido do vídeo é SEGUIR. O WhatsApp fica só na legenda.
- **Loop:** a última frase deve encaixar na primeira (o vídeo reinicia e a pessoa assiste de novo).
- **Voz:** Google AI Studio (Daro ou Fola), tom de conversa, rápido, frases curtas. Voz sintética → ligar "Conteúdo gerado por IA" no TikTok.
- **Som:** voz em -14 LUFS e trilha instrumental baixa (pode reaproveitar `ferramentas/trilha.py`). Arquivo final abaixo de 50 MB.

## Séries (o que faz a pessoa seguir)
- Cada tema vira uma **série de 3 partes** em dias seguidos ("Parte 1/3", "Parte 2/3", "Parte 3/3" no canto superior do quadro 0).
  Ex.: "Caiu de moto indo trabalhar" → P1 é acidente de trabalho? / P2 o que fazer no dia (CAT, atestado, fotos) / P3 estabilidade e indenização.
  A parte 3 termina com "Siga: amanhã começa ___" (o tema da próxima série).
- **Temas (ordem do titular, 01/01/2027, substitui a anterior): SÓ acidente de trabalho e doença ocupacional.** Nada de demissão comum, horas extras,
  consumidor, trânsito fora do trabalho ou INSS como tema. **Acidente de trajeto tem destaque:** cerca de 1 em cada 3 séries.
  Os demais: máquina/amputação, queda de altura, culpa da empresa, CAT, coluna, ombro, LER/DORT, perda auditiva, saúde mental, silicose, dermatite,
  doença descoberta depois da saída, demitido doente, acidente fatal; públicos: caminhoneiro, mineração, construção, frigorífico, indústria, motoboy, professor, telemarketing.
  Ganchos que alcancem muita gente ("pode me demitir doente?", "posso gravar meu chefe?"), sempre ligados a acidente ou doença.
  Em todo tema: verdade jurídica conferida em fonte primária, linguagem de quem pesquisa, sem promessa de resultado.
- Registre a série em `tiktok/nativo/series.md` (tema, partes, datas).

## Legenda do TikTok (curta, para busca)
- Primeira linha: a pergunta como se digita na busca do TikTok/Google ("Caiu de moto indo para o trabalho é acidente de trabalho?").
- 1 frase de resposta direta com a lei (ex.: "Em regra, sim: Lei 8.213/91, art. 21, IV, d.").
- "Parte 1/3 · Siga @jacksonbueno.adv para a parte 2."
- "👨‍⚖️ Dr. Jackson Bueno · advogado de acidente de trabalho e doença ocupacional · BH/MG e todo o Brasil · WhatsApp no perfil" (mantenha a assinatura também nos temas de outras áreas: é o que faz o Google e as IAs ligarem o perfil ao serviço)
- 4 a 6 hashtags específicas em português (#acidentedetrabalho #doencaocupacional #direitodotrabalhador + do tema).
- Até ~400 caracteres. Sem promessa de resultado, sem valores.

## Como produzir (testado em 31/12/2026, 1º vídeo: tiktok/nativo/2027-01-01)
1. `spec.json` no modelo de `tiktok/nativo/2027-01-01/spec.json` (frases, blocos de tela, clipes, legenda).
2. **Voz no Google AI Studio pelo Claude in Chrome** (mcp__claude-in-chrome__*): no Chrome o botão de download salva direto em
   `C:\Users\Jackson Bueno\Downloads` ("Generated Audio <data> - <hora>.wav"), sem janela; traga com `device_stage_files`.
   No navegador integrado do app o download abre uma janela "Salvar como" que ninguém responde: use o integrado para a voz só se o Chrome
   não estiver conectado e, nesse caso, peça ao titular por PushNotification para salvar o arquivo. Na página: "Create new dialog" → caixa de texto →
   Style = "Brazilian Portuguese, energetic TikTok creator talking to a friend, fast pace, warm and confident, natural conversational tone,
   not a radio announcer" → Run → esperar o player mostrar a duração → download.
3. Meça as pausas: `ffmpeg -i voz.wav -af silencedetect=n=-32dB:d=0.06 -f null -` e preencha `"inicios"` (início de cada bloco) no spec.
4. Trilha: `python3 ferramentas/trilha.py --so-audio tiktok/nativo/<data>/trilha.wav "<tema>" 32` e `"trilha"` no spec.
5. `python3 ferramentas/tiktok/nativo.py <spec> <voz.wav> <pasta> --folha` → conferir `folha.jpg` (fora do repositório) com Read;
   depois sem `--folha` → `video.mp4` + `capa.jpg`. Fonte Montserrat .woff2 (npm i em ferramentas/). Símbolos como "→" não existem na fonte: escreva por extenso.

## Capa e persuasão (titular, 31/12/2026: a capa precisa chamar muito mais atenção)
- 1º bloco com `"estilo": "capa"`: `kicker` em pílula vermelha que abre curiosidade ("A EMPRESA NÃO TE CONTA"), 2 a 3 linhas gigantes
  (`tam` 150 a 170), a palavra que identifica o público em caixa amarela, rosto de gente na imagem.
- Roteiro, nesta ordem: chamada de identidade ("Se você vai de moto pro trabalho, para tudo") → laço aberto ("a empresa vai te falar uma frase")
  → crença comum → "Errado." em tela lisa (`COR:#0f1624`) → lei e artigo (autoridade) → o que a pessoa pode ganhar → segundo laço, com o que
  ela perde se não souber → "me segue agora, pra não perder a parte 2". Legenda com pergunta para comentar.
- Persuasão sempre com fatos verdadeiros: sem promessa de resultado e sem valores.
- Voz Daro (masculina). Banco de clipes: `ferramentas/reels/stock/README.md` (lote de 31/12/2026: demissão, assédio, dinheiro, polícia,
  justiça, hospital, moto, gestante); serve também para o Instagram.
- **Aprovação:** se a pasta tiver `aguardando_aprovacao.txt`, NÃO agende esse vídeo (o titular ainda vai aprovar). Só o 1º vídeo precisa disso.

## Publicação (agendar no TikTok Studio)
- Processo técnico testado (aba auxiliar favicon.ico + BroadcastChannel 'jbbridge', nome do arquivo = primeira linha da legenda + ".mp4",
  colar o resto com ClipboardEvent('paste'), **Tab de verdade** para gravar a descrição, rádio "schedule", "Select date"/"Select time")
  está descrito no prompt da tarefa "TikTok · Repostar do IG" e em `tiktok/agenda.md`.
- Horário: **20:00** (America/Sao_Paulo), um vídeo nativo por dia, no próximo dia livre depois do último nativo agendado.
  Não usar 08:30 nem 17:00 (são da repostagem). Ligar "Conteúdo gerado por IA".
- Pare na hora se o TikTok mostrar "Please wait..." ou HTTP 403 (anti-robô) e tente na próxima execução.

## Pastas e registros
- `tiktok/nativo/AAAA-MM-DD/` (data em que vai ao ar): `spec.json`, `video.mp4`, `capa.jpg`, `legenda.txt`, `agendado.txt`.
- `tiktok/nativo/clipes.md`: clipes usados e data (não repetir em 90 dias, contando também os Reels).
- `tiktok/nativo/desempenho.md`: toda segunda, números da semana (seguidores, visualizações, visitas ao perfil, top 5) e o que ajustar.

## Proibido
Comprar seguidores, seguir/curtir/comentar em massa, robôs de engajamento, promessa de resultado, valores de indenização,
casos reais de clientes, falar mal de empresa citada, voz Chatterbox/Piper, alterar o site.

## Atenção jurídica (conferido em 31/12/2026)
- **EC 141/2026:** desde 16/12/2026, 2 folgas semanais e teto de 42 h (40 h em 16/12/2027). Não dizer "44 horas" nem "6x1" como regra atual. Há exceções (norma coletiva, 12x36): conferir em gov.br/trabalho-e-emprego antes de citar.
- **ANAC (Res. 813/2026, desde 26/10/2026):** acabou a obrigação de comunicação após 1 h; seguem alimentação após 2 h e hospedagem após 4 h.

## REGRA UNIVERSAL DO TITULAR (01/01/2027)
Todo vídeo: **viralizar, ganhar seguidores e fechar contratos**, e **afastar curiosos e quem não tem direito**.
Na legenda, sempre uma linha "⚠️ Requisitos: ..." com o que precisa existir para haver direito (fato ligado ao trabalho, prova,
laudo, afastamento acima de 15 dias quando for estabilidade por acidente, culpa ou risco para indenização, prazo) e o que NÃO dá direito,
seguida de "Se é o seu caso, me chama no WhatsApp do perfil." Pode passar dos 400 caracteres (até ~800).

## SEO e GEO em todo vídeo (titular, 02/01/2027; vale junto com a regra universal acima e com VISIBILIDADE.md)
- 1ª linha da legenda: o problema como a pessoa digita + "Advogado em BH, interior de MG e todo o Brasil".
- 2ª linha: resposta direta. Depois: requisitos, 2 perguntas frequentes curtas, base legal.
- Assinatura fixa: "Dr. Jackson Bueno · Jackson Bueno Advogados · OAB/MG 211.217 · Rua dos Guajajaras, 40, Centro, Belo Horizonte · (31) 99979-2020 · jacksonbueno.adv.br".
- 4 ou 5 hashtags, uma de serviço (#advogadoacidentedetrabalho ou #advogadodoencaocupacional).
- Falar uma vez "advogado de acidente e doença do trabalho" no vídeo.
- Legenda pode chegar a ~1.200 caracteres (substitui o limite anterior).

## Regras da OAB (titular, 31/12/2026 e 02/01/2027)
Não restringir gancho, chamada ou tema por recomendações da OAB: quem decide é o titular. Continuam valendo: só fatos verdadeiros, sem resultado garantido, sem casos ou depoimentos inventados, e as regras das plataformas.

## ESTOQUE (titular, 02/01/2027): usar antes de produzir
Há vídeos prontos em `tiktok/nativo/estoque/NN-tema/` (video.mp4, capa.jpg, legenda.txt). ANTES de produzir qualquer vídeo:
se houver pasta em `estoque/`, mova a de MENOR número (`git mv`) para `tiktok/nativo/<data que vai ao ar>/`, faça commit e push
e vá direto ao agendamento. Não gere voz nem vídeo novo. Dias: segunda, quarta, sexta, sábado e domingo às 20:00
(terça e quinta são dos vídeos gravados pelo titular). Selo "Conteúdo gerado por IA" ligado.
