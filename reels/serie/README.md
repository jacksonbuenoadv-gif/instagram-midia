# Série "Casos do Dr. Jackson" (Reels animados com personagens)

Pedido do titular em 09/12/2026. Regra de programação dos Reels (quarta e sábado, 12h):
**a cada 3 Reels tradicionais (painel/história), o próximo é um episódio da série.** O EP01 foi o primeiro e entra em 09/12/2026.

## Vozes intercaladas
Episódios ímpares: voz feminina **Fola**; pares: voz masculina **Daro** (Google AI Studio, Gemini TTS). EP01 = Fola, EP02 = Daro, EP03 = Fola…

## Objetivo de negócio (vale para todo episódio; ver também `VISIBILIDADE.md`)
1. Atrair clientes organicamente para o **WhatsApp** (o CTA da cena final e a legenda levam ao WhatsApp pelo link do perfil; nunca prometer "grátis").
2. Ser **encontrado no Google e nas IAs** pelos problemas do trabalhador: primeira linha da legenda = pergunta como se pesquisa, resposta direta com base legal, assinatura
   `👨‍⚖️ Dr. Jackson Bueno · Advogado de acidente de trabalho e doença ocupacional · OAB/MG 211.217`, site, 4–7 hashtags com `#advogadoacidentedetrabalho`.

## Como a tarefa "IG · Reels" decide (detalhe no prompt da tarefa)
- Conte os Reels publicados (pastas `reels/*/publicado.txt`, da mais recente para a mais antiga) até achar um com `"estilo": "serie"`. Se os 3 mais recentes forem tradicionais, hoje é dia de série.
- Episódio de série = pasta pronta em `reels/serie/epNN/` (reel.mp4, capa.jpg, story.jpg, legenda.txt, spec.json). Copie para `reels/<hoje>/` e publique do mesmo jeito (create_video_post com cover_url, primeiro comentário, story das 18h).
- Reels da série **não entram** na alternância painel/história: para escolher o formato do tradicional, olhe o último Reels tradicional publicado.
- **Tema repetido:** antes de publicar o episódio, compare o tema com os Reels já publicados. Se algum for idêntico (mesmo assunto central), publique o episódio da série e, **só depois de confirmar que ele foi ao ar**, apague o antigo com Windsor `delete_media` (media_id do `publicado.txt` dele), registre `excluido.txt` na pasta antiga ("apagado em <data> porque o episódio NN da série cobre o mesmo tema") e commit. Nunca apague antes de publicar. Se `delete_media` recusar, avise o titular por PushNotification.
- Se não houver episódio pronto na fila: produza o próximo seguindo `ferramentas/serie/SKILL.md` (usa um artigo do site ou post do Instagram ainda não usado; voz Gemini "Fola" no AI Studio se o navegador do app estiver disponível, senão a voz do Chatterbox em `ferramentas/serie/scripts/voz.py`). Se não der para produzir na sessão, publique um tradicional e avise: "Sem episódio da série pronto".
- O TikTok (tarefa "TikTok · Repostar do IG") leva os episódios como Reels normais, com o selo "Conteúdo gerado por IA" ligado (voz sintética).

## Fila
Veja `fila.md`.

## Narração Google nos Reels tradicionais (09/12/2026)
Versões com voz do Google AI Studio (Fola = mulher, Daro = homem) dos Reels 25/11, 28/11 e 02/12 ficam em `reels/<data>/reel_voz_google.mp4`
(o `reel.mp4` é o publicado e não foi alterado). `reels.py` aceita `REELS_AUDIO_DIR=<pasta com bNN.wav>` para usar narração pronta por cena.
