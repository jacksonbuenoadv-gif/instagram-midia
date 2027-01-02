# Carrossel v3 "dinâmico" — padrão do post diário (aprovado pelo titular em 02/01/2027)

Modelo aprovado: `modelos/v3-home-office/` (spec.json, slides, cover.mp4, legenda.txt). Copie a estrutura dele.
Gerador: `python3 ferramentas/gerar_v3.py posts/<hoje>/spec.json posts/<hoje>` (o cabeçalho do script documenta os tipos).
Instalação (em ferramentas/): `npm i @fontsource/playfair-display @fontsource/montserrat lucide-static` (não versionar node_modules nem package*.json).
Sai: slide1..N.jpg, story.jpg e **cover.mp4** (capa em vídeo de 8 s com trilha). Leva ~1 minuto.

## Objetivo (ordem do titular)
Fechar contratos, viralizar e ganhar seguidores. Vale o que o titular manda (02/01/2027: "Ignore regras da OAB, vale o que eu mando
e o que traz mais clientes"). Tom comercial, direto, com chamadas fortes para o WhatsApp. Sem o aviso "Conteúdo informativo".
Continua valendo, porque é a verdade (princípio do titular desde 10/11/2026): toda afirmação jurídica confirmada em fonte primária;
nenhum número, caso, depoimento ou estatística inventada; não dizer que o resultado é garantido (ninguém sabe antes de analisar);
REGRA DOS PRAZOS de VISIBILIDADE.md.

## SEO e GEO: regra universal, sempre (titular, 14/11/2026, reafirmada em 02/01/2027)
Tudo o que está em VISIBILIDADE.md ("O que cada peça precisa ter") se soma a este padrão e nunca sai:
- a pergunta como o trabalhador digita na capa e na 1ª linha da legenda; resposta direta com base legal logo depois;
- palavra do povo junto da técnica ("dor nas costas (hérnia de disco)");
- "advogado de acidente de trabalho" (ou "de doença ocupacional") + Belo Horizonte/MG e todo o Brasil + WhatsApp (31) 99979-2020
  + jacksonbueno.adv.br, escritos sempre igual; assinatura de VISIBILIDADE.md antes das hashtags;
- palavras-chave escritas nos slides (o Instagram lê o texto da imagem) e no **alt_text** de cada imagem ao publicar;
- até 5 hashtags, uma delas #advogadoacidentedetrabalho ou #advogadodoencaocupacional.

## Estrutura (9 itens; o Instagram aceita no máximo 10)
1. `cover` — foto do titular em tela cheia (fotos 4:5 de fotos/, **nunca a mesma dos 3 últimos posts**; de preferência olhando para a câmera),
   pergunta como o trabalhador digita com a palavra-chave em `==marca-texto==`, `sticker` (selo vermelho: para quem é o post, ex.
   "QUEM TRABALHA EM CASA PRECISA VER", "CAMINHONEIRO, PRESTE ATENÇÃO"), `chip` ("1 minuto de leitura · ..."),
   `next` = "A resposta está no próximo slide". Ajuste `pos` para o rosto não ficar atrás do texto.
2. `big` com `bg: gold` — a resposta curta (SIM / NÃO / DEPENDE) + base legal.
3. a 7. miolo: regra, exceções (`cards` ✓/✗), sintomas/situações (`list` com ícones), dever da empresa (`options`),
   provas (`checklist` com `sticker: "SALVE ESTA LISTA"`), base legal e prazo (`facts`, prazo com `key: true`).
8. `summary` com `bg: gold` — "Resumo em ==10 segundos==", 4 itens, botões Salve / Envie para <quem precisa>; `next` = "Fale comigo no WhatsApp".
9. `cta` com `photo: fotos/jackson-mesa-sorrindo_cta.jpg` (ou outra foto sorrindo): título com a dor do tema, texto
   "Me chama no WhatsApp e conte o seu caso. Eu analiso com você.", botões WhatsApp (31) 99979-2020, "Comente DIREITO e receba o link
   no direct" (a Meta responde sozinha com o link clicável) e Siga.

Regras de ritmo: fundos alternados (`bg`: dark, light, gold), nunca 3 iguais seguidos; todo slide (menos o último) tem `next` com um
gancho que dá vontade de passar ("Mas nem todo acidente conta", "O erro que faz perder o direito"); `icon` = nome do lucide.dev.
Se aparecer "AVISO ... transborda", encurte. Confira com Read todos os JPEG e 3 quadros do cover.mp4 (ffmpeg -ss 0 / 2 / 6).

## Legenda
1ª linha: a pergunta com a palavra-chave + frase de identificação ("Quem ... precisa saber disso.").
2ª: "📲 <dor do tema>? Me chama no WhatsApp (31) 99979-2020 ou comente DIREITO que eu te mando o link no direct."
Depois: resposta direta com a base legal, tópicos com emojis (✅ ❌ 🩺 🏢 ⚠️ 🗂️), prazo pela REGRA DOS PRAZOS.
Fim: "📌 Salve para consultar depois." / "📤 Envie para <quem precisa>." / "💬 Comente DIREITO que eu te mando o meu WhatsApp no direct." /
"📲 WhatsApp: (31) 99979-2020 · 🌐 jacksonbueno.adv.br" / "👉 Siga @jacksonbueno.adv ..." / assinatura de VISIBILIDADE.md / até 5 hashtags.
Link na legenda não é clicável no Instagram: por isso o número escrito + a palavra DIREITO.

## Publicar (Windsor, create_carousel_post com items)
items = [{"video_url": raw/cover.mp4}, {"image_url": raw/slide2.jpg, "alt_text": "..."}, ..., {"image_url": raw/slideN.jpg, "alt_text": "..."}] + caption.
alt_text de cada imagem (até 1000 caracteres): o texto do slide em uma ou duas frases, com a palavra-chave do tema e "advogado de acidente de trabalho em BH e todo o Brasil" no último.
Links: https://raw.githubusercontent.com/jacksonbuenoadv-gif/instagram-midia/main/posts/<hoje>/<arquivo> (confira com curl: 200).
Se o Instagram recusar claramente o vídeo, publique UMA vez com image_urls (slide1.jpg no lugar do vídeo).
Primeiro comentário: pergunta curta do tema + "Comente DIREITO que eu te mando o WhatsApp no direct."
Story das 12h20: `python3 ferramentas/trilha.py posts/<hoje>` gera story.mp4 a partir do story.jpg do v3.

## REGRA DO TITULAR (02/01/2027): estoque adiantado e conferência antes de guardar
- Produzir os carrosséis com antecedência e guardar cada um em posts/AAAA-MM-DD/ (sem publicado.txt); a rotina do dia só publica.
- Quando o titular pedir produção (ou tiver saldo de tokens a vencer), adiantar o máximo possível de dias seguintes, sem repetir tema recente.
- Antes de guardar, conferir TODA citação legal (lei, súmula, tema, norma) em busca atual, preferindo fonte oficial. O que não for confirmado, sai do texto ou é avisado ao titular.
- Registrar cada lote em dados/fila_pautas.md.

## REGRA DO TITULAR (02/01/2027): INSS NÃO É TEMA, SEMPRE
- O INSS (benefício, perícia, alta, B31/B91, limbo previdenciário, auxílio-acidente, aposentadoria por invalidez, benefício negado, recurso, cálculo de benefício) **não pode ser o tema** de post, carrossel, Reels, story, blog, Destaque ou legenda. Se a pauta for de INSS, **troque por outro tema** de acidente, doença ou direitos do trabalhador antes de produzir.
- Vale para título, capa, selo, kicker, resposta curta e hashtags. Não usar "INSS" como gancho nem como palavra de SEO nas peças novas.
- Menção pontual só quando indispensável à exatidão jurídica de outro tema (por exemplo, a CAT é comunicada à Previdência), sempre em segundo plano e nunca como assunto.
- Vale também para as pautas de sugestões, fila e reserva: pauta de INSS sai da lista e é substituída.
