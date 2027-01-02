"""Gerador de carrosseis v3 "DINÂMICO" @jacksonbueno.adv — 1080x1350 JPEG + capa em vídeo (MP4 com trilha).
Uso: python3 ferramentas/gerar_v3.py spec.json pasta_saida [--sem-video]
Requisitos (em ferramentas/): npm i @fontsource/playfair-display @fontsource/montserrat lucide-static
pip install playwright pillow numpy; Chrome em /usr/bin/google-chrome; ffmpeg.

O QUE MUDA EM RELAÇÃO AO gerar.py (princípios de retenção):
 - barra de progresso no topo (estilo stories): a pessoa vê que há uma sequência e quer completar;
 - "gancho para o próximo slide" no rodapé de cada slide (campo "next"), com seta grande: puxa o deslize;
 - ritmo de fundos (campo "bg": dark | light | gold) — nunca 3 iguais seguidos;
 - selos inclinados (campo "sticker") para parar o dedo; ícones (campo "icon", nomes do lucide.dev);
 - marca-texto: ==texto== = destaque dourado com fundo (palavra-chave); *texto* = itálico dourado; **texto** = negrito;
 - tipografia maior (leitura no celular sem zoom) e conteúdo ocupando o slide inteiro;
 - penúltimo slide "summary" (resumo para SALVAR e ENVIAR: salvamentos e envios são o que mais dá alcance);
 - último slide "cta" com foto do titular, pedido de seguir e de comentar a dúvida (gera conversa e contrato);
 - capa em VÍDEO (cover.mp4, 8 s, 4:5, com trilha original): no feed o vídeo se mexe e chama o olho.
   O 1º quadro do vídeo é a capa completa (vira a miniatura do post). Desligue com "video_cover": false.

Tipos de slide ("type"):
 cover    {kicker, title, sub?, photo, sticker?, chip?, next?, pos?}   foto 4:5 de fotos/ em tela cheia
 big      {bg?, kicker, big, big_label, paragraphs[], src?, icon?, next?}
 cards    {bg?, title, cards:[{code, tag, ok, items:[{y, text}]}], tip?, next?}
 list     {bg?, kicker?, title, intro?, items:[{b, span, icon?}], src?, sticker?, next?}
 options  {bg?, kicker?, title, intro?, options:[{b, span, icon?}], warn?, sticker?, next?}
 checklist{bg?, kicker?, title, items:[{t, small, icon?}], sticker?, next?}
 facts    {bg?, kicker?, title, items:[{icon, label, text}], src?, next?}   (blocos com ícone; bom para base legal)
 summary  {bg?, title, items[], save?, share?}                              (resumo para salvar/enviar)
 cta      {title, text, photo?, whatsapp?, keyword?, follow?}             (sempre o último: WhatsApp, palavra DIREITO, seguir)
Spec: {"oab": "...", "story": true, "video_cover": true, "seed": "AAAA-MM-DD", "slides": [...]}
Limite do Instagram: no máximo 10 itens no carrossel.
"""
import sys, json, re, pathlib, os, subprocess, shutil
from playwright.sync_api import sync_playwright
from PIL import Image

spec = json.load(open(sys.argv[1], encoding="utf-8"))
OUT = pathlib.Path(sys.argv[2]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
SEM_VIDEO = "--sem-video" in sys.argv
OAB = spec.get("oab", "OAB/MG 211.217")
BASE = pathlib.Path(__file__).resolve().parent
REPO = BASE.parent
F = (BASE / "node_modules/@fontsource").as_uri()
ICONS = BASE / "node_modules/lucide-static/icons"
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
SL = spec["slides"]; TOTAL = len(SL)
if TOTAL > 10: sys.exit("ERRO: o Instagram aceita no máximo 10 itens no carrossel")

def icon(name, size=48, stroke=2.2):
    p = ICONS / f"{name}.svg"
    if not p.exists(): raise FileNotFoundError(f"ícone não existe: {name} (veja lucide.dev)")
    s = p.read_text()
    s = re.sub(r'width="\d+"', f'width="{size}"', s, count=1); s = re.sub(r'height="\d+"', f'height="{size}"', s, count=1)
    s = re.sub(r'stroke-width="[\d.]+"', f'stroke-width="{stroke}"', s)
    return re.sub(r"<!--.*?-->", "", s, flags=re.S).strip()

def fw(fam, f, w, it=False):
    st = "italic" if it else "normal"
    return f"@font-face{{font-family:{fam};src:url({F}/{f}-latin-{w}-{st}.woff2);font-weight:{w};font-style:{st}}}"
FONTS = "".join([fw("PF", "playfair-display/files/playfair-display", w, i) for w in (700, 800, 900) for i in (0, 1)] +
                [fw("MS", "montserrat/files/montserrat", w, i) for w in (500, 600, 700, 800, 900) for i in (0, 1)])

CSS = FONTS + """
:root{--toga:#0f1624;--navy:#0b111e;--gold:#daa843;--gold2:#f3c35a;--goldd:#a9781f;--perg:#fbf8f2;--ink:#0f1624;
 --muted:#aab0bd;--green:#22a86b;--red:#e5484d}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px} body.story{height:1920px} html:has(body.story){height:1920px}
body{font-family:MS;color:var(--perg);position:relative;overflow:hidden;
 background:radial-gradient(1100px 900px at 100% 0%,#26304a 0%,rgba(38,48,74,0) 60%),linear-gradient(160deg,#070b15 0%,#111829 60%,#1a2236 100%)}
body.light{background:radial-gradient(900px 700px at 100% 0%,#fff 0%,rgba(255,255,255,0) 60%),linear-gradient(180deg,#fbf8f2 0%,#f1ebdf 100%);color:var(--ink)}
body.gold{background:radial-gradient(900px 700px at 0% 0%,#ffd77a 0%,rgba(255,215,122,0) 60%),linear-gradient(150deg,#f0bd52 0%,#daa843 50%,#b98a2e 100%);color:var(--ink)}
/* grão de filme: tira o aspecto "digital chapado" */
.grain{position:absolute;inset:0;opacity:.07;pointer-events:none;z-index:50;mix-blend-mode:overlay;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}
.wm{position:absolute;right:-90px;bottom:120px;opacity:.06;z-index:0} body.gold .wm{opacity:.10} body.light .wm{opacity:.07;color:var(--goldd)}
/* topo */
.prog{position:absolute;left:56px;right:56px;top:40px;display:flex;gap:8px;z-index:20}
.prog i{flex:1;height:7px;border-radius:4px;background:rgba(255,255,255,.22);overflow:hidden;position:relative}
.prog i b{position:absolute;inset:0;background:var(--gold);border-radius:4px}
.prog i.on b{width:100%} .prog i.off b{width:0}
body.light .prog i{background:rgba(15,22,36,.13)} body.gold .prog i{background:rgba(15,22,36,.18)} body.gold .prog i b{background:var(--ink)}
.head{position:absolute;left:56px;right:56px;top:74px;display:flex;align-items:center;justify-content:space-between;z-index:20}
.who{display:flex;align-items:center;gap:16px}
.mono{width:64px;height:64px;border-radius:50%;border:2.5px solid var(--gold);display:flex;align-items:center;justify-content:center;
 font-family:PF;font-weight:800;font-size:27px;color:var(--gold);background:rgba(8,12,22,.35)}
.who b{display:block;font-size:25px;font-weight:800;letter-spacing:.2px}
.who small{display:block;font-size:17px;font-weight:700;letter-spacing:3px;color:var(--gold);margin-top:3px}
body.light .mono{background:#fff;color:var(--goldd);border-color:var(--goldd)} body.light .who small{color:var(--goldd)}
body.gold .mono{border-color:var(--ink);color:var(--ink);background:transparent} body.gold .who small{color:var(--ink);opacity:.7}
.save{display:flex;align-items:center;gap:10px;font-size:21px;font-weight:800;letter-spacing:2px;color:var(--gold);
 border:2px solid rgba(218,168,67,.55);padding:10px 18px;border-radius:999px}
body.light .save{color:var(--goldd);border-color:rgba(169,120,31,.5)} body.gold .save{color:var(--ink);border-color:rgba(15,22,36,.45)}
/* miolo */
.main{position:absolute;left:72px;right:72px;top:190px;bottom:205px;display:flex;flex-direction:column;justify-content:center;z-index:10}
.kicker{display:inline-flex;align-items:center;gap:12px;align-self:flex-start;font-size:23px;font-weight:800;letter-spacing:4px;
 color:var(--gold);margin-bottom:30px}
.kicker:before{content:"";width:46px;height:5px;border-radius:3px;background:var(--gold)}
body.light .kicker{color:var(--goldd)} body.light .kicker:before{background:var(--goldd)}
body.gold .kicker{color:var(--ink)} body.gold .kicker:before{background:var(--ink)}
h1{font-family:MS;font-weight:900;font-size:98px;line-height:1.02;letter-spacing:-2.5px}
h2{font-family:MS;font-weight:900;font-size:76px;line-height:1.04;letter-spacing:-2px;margin-bottom:34px}
em{font-family:PF;font-style:italic;font-weight:800;color:var(--gold);letter-spacing:-1px}
body.light em{color:var(--goldd)} body.gold em{color:var(--perg)}
.hl{background:linear-gradient(180deg,transparent 0 8%,var(--gold) 8% 92%,transparent 92%);color:var(--ink);padding:0 .14em;
 border-radius:.1em;-webkit-box-decoration-break:clone;box-decoration-break:clone;position:relative}
body.gold .hl{background:linear-gradient(180deg,transparent 0 8%,var(--ink) 8% 92%,transparent 92%);color:var(--gold2)}
.p{font-size:39px;line-height:1.42;font-weight:500;color:#e7e3db}
.p strong{font-weight:800;color:#fff}
body.light .p{color:#333845} body.light .p strong{color:var(--ink)}
body.gold .p{color:#1b2232} body.gold .p strong{color:#000}
.p+.p{margin-top:22px}
.src{margin-top:30px;display:inline-flex;align-self:flex-start;gap:10px;align-items:center;font-size:22px;font-weight:800;letter-spacing:1.5px;
 color:var(--gold);background:rgba(218,168,67,.12);border-radius:10px;padding:10px 16px}
body.light .src{color:var(--goldd);background:rgba(169,120,31,.1)} body.gold .src{color:var(--ink);background:rgba(15,22,36,.12)}
/* selo inclinado */
.sticker{position:absolute;z-index:30;top:160px;right:60px;transform:rotate(4deg);background:var(--red);color:#fff;
 font-weight:900;font-size:25px;letter-spacing:2px;padding:14px 22px;border-radius:12px;box-shadow:0 10px 30px rgba(0,0,0,.35);
 display:flex;align-items:center;gap:10px;max-width:520px;line-height:1.15}
.sticker.y{background:var(--gold2);color:var(--ink)}
/* rodapé: gancho para o próximo slide */
.next{position:absolute;left:56px;right:56px;bottom:52px;height:112px;z-index:20;display:flex;align-items:center;justify-content:space-between;
 gap:24px;padding:0 14px 0 34px;border-radius:999px;background:rgba(255,255,255,.07);border:2px solid rgba(255,255,255,.14)}
.next span{font-size:30px;font-weight:800;line-height:1.15}
.next span small{display:block;font-size:18px;font-weight:800;letter-spacing:3px;color:var(--gold);margin-bottom:4px}
.arrow{flex:none;width:84px;height:84px;border-radius:50%;background:var(--gold);color:var(--ink);display:flex;align-items:center;justify-content:center;
 position:relative}
.arrow:after{content:"";position:absolute;inset:-10px;border-radius:50%;border:3px solid var(--gold);opacity:.45}
body.light .next{background:#fff;border-color:rgba(15,22,36,.1);box-shadow:0 10px 30px rgba(15,22,36,.08)} body.light .next span small{color:var(--goldd)}
body.gold .next{background:rgba(15,22,36,.1);border-color:rgba(15,22,36,.25)} body.gold .next span small{color:var(--ink);opacity:.7}
body.gold .arrow{background:var(--ink);color:var(--gold2)} body.gold .arrow:after{border-color:var(--ink)}
/* capa com foto */
.ph{position:absolute;inset:0;background-size:cover;z-index:0;transform-origin:50% 30%}
.phg{position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(7,11,21,.92) 0%,rgba(7,11,21,.55) 13%,rgba(7,11,21,0) 24%,rgba(7,11,21,0) 34%,rgba(7,11,21,.82) 56%,#070b15 78%)}
body.cover .main{top:auto;bottom:205px;justify-content:flex-end}
body.cover h1{text-shadow:0 4px 30px rgba(0,0,0,.5)}
.chip{display:inline-flex;align-self:flex-start;align-items:center;gap:10px;margin-top:30px;font-size:24px;font-weight:700;color:#d9dbe1;
 background:rgba(255,255,255,.1);border:1.5px solid rgba(255,255,255,.2);border-radius:999px;padding:12px 22px}
body.cover .next{background:var(--gold);border-color:var(--gold);color:var(--ink)} body.cover .next span small{color:var(--ink);opacity:.7}
body.cover .arrow{background:var(--ink);color:var(--gold2)} body.cover .arrow:after{border-color:var(--ink)}
/* big */
.bigrow{display:flex;flex-wrap:wrap;align-items:flex-end;gap:18px 26px;margin-bottom:34px}
.big{font-family:MS;font-weight:900;font-size:230px;line-height:.82;letter-spacing:-8px;padding-top:24px}
.bigl{font-family:PF;font-style:italic;font-weight:800;font-size:88px;line-height:1;padding-bottom:8px;white-space:nowrap}
body.gold .bigl{color:var(--perg)}
.rule{width:130px;height:8px;border-radius:4px;background:var(--gold);margin:6px 0 38px} body.gold .rule{background:var(--ink)}
/* cards */
.cards{display:flex;gap:26px}
.card{flex:1;border-radius:32px;padding:36px 32px;background:rgba(255,255,255,.05);border:2px solid rgba(255,255,255,.12);position:relative}
.card.ok{border:3px solid var(--gold);background:linear-gradient(160deg,rgba(218,168,67,.18),rgba(218,168,67,.04))}
.card .badge{width:82px;height:82px;border-radius:24px;display:flex;align-items:center;justify-content:center;margin-bottom:22px}
.card.ok .badge{background:var(--green);color:#fff} .card.no .badge{background:var(--red);color:#fff}
.code{font-weight:900;font-size:50px;line-height:1.02;letter-spacing:-1px}
.card.ok .code{color:var(--gold)}
.tag{font-size:23px;font-weight:700;margin:10px 0 26px;color:var(--muted);line-height:1.3}
.li{display:flex;gap:14px;font-size:29px;line-height:1.3;margin-bottom:20px;font-weight:600}
.li .ic{flex:none;width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;margin-top:-1px}
.ic.y{background:rgba(34,168,107,.2);color:#3ed392} .ic.n{background:rgba(229,72,77,.2);color:#ff7a7e}
.tip{margin-top:34px;font-size:31px;line-height:1.35;font-weight:700;display:flex;gap:18px;align-items:center;
 background:rgba(218,168,67,.12);border-radius:24px;padding:24px 28px;color:#f1e6cc}
.tip .t{flex:none;color:var(--gold)}
/* list / checklist (linhas com ícone) */
.rows{display:flex;flex-direction:column;gap:18px;margin-top:6px}
.row{display:flex;gap:26px;align-items:center;border-radius:28px;padding:24px 28px;background:rgba(255,255,255,.06);border:2px solid rgba(255,255,255,.1)}
body.light .row{background:#fff;border-color:rgba(15,22,36,.07);box-shadow:0 12px 30px rgba(15,22,36,.07)}
body.gold .row{background:rgba(255,255,255,.28);border-color:rgba(15,22,36,.12)}
.bubble{flex:none;width:96px;height:96px;border-radius:28px;display:flex;align-items:center;justify-content:center;
 background:linear-gradient(145deg,var(--gold2),var(--goldd));color:var(--ink);position:relative}
.bubble .n{position:absolute;top:-10px;left:-10px;width:40px;height:40px;border-radius:50%;background:var(--ink);color:var(--gold2);
 font-size:21px;font-weight:900;display:flex;align-items:center;justify-content:center;border:3px solid var(--gold2)}
body.gold .bubble{background:var(--ink);color:var(--gold2)}
.row b{display:block;font-size:37px;font-weight:800;line-height:1.15;letter-spacing:-.5px}
.row span{display:block;font-size:27px;line-height:1.35;font-weight:500;margin-top:6px;color:#c8ccd4}
body.light .row span{color:#555b68} body.gold .row span{color:#2a3142}
.intro{margin:-8px 0 30px}
/* options */
.opts{display:flex;gap:24px;margin-bottom:30px}
.opt{flex:1;border-radius:30px;padding:34px 30px;background:linear-gradient(160deg,rgba(218,168,67,.16),rgba(218,168,67,.03));border:2.5px solid var(--gold)}
.opt .bubble{width:84px;height:84px;margin-bottom:22px}
.opt b{display:block;font-family:PF;font-style:italic;font-weight:800;font-size:54px;color:var(--gold);margin-bottom:12px}
.opt span{font-size:29px;line-height:1.38;font-weight:600}
.warn{border-radius:24px;padding:26px 30px;background:rgba(229,72,77,.14);border:2.5px solid rgba(229,72,77,.7);font-size:29px;line-height:1.38;
 font-weight:700;display:flex;gap:18px;align-items:center}
.warn .t{flex:none;color:#ff7a7e}
/* facts */
.facts{display:flex;flex-direction:column;gap:20px}
.fact{display:flex;gap:26px;align-items:flex-start;padding:28px 30px;border-radius:28px;background:rgba(255,255,255,.055);border-left:8px solid var(--gold)}
.fact .bubble{width:80px;height:80px;border-radius:24px}
.fact label{display:block;font-size:22px;font-weight:900;letter-spacing:3px;color:var(--gold);margin-bottom:8px}
.fact div.tx{font-size:30px;line-height:1.38;font-weight:600;color:#e7e3db}
.fact div.tx strong{color:#fff;font-weight:900}
.fact.key{background:linear-gradient(120deg,rgba(218,168,67,.22),rgba(218,168,67,.05))}
/* summary */
.sumt{font-size:66px!important;margin-bottom:60px!important}
.sumcard{background:var(--perg);color:var(--ink);border-radius:36px;padding:44px 44px 34px;box-shadow:0 30px 60px rgba(0,0,0,.25);position:relative}
.sumcard .stamp{position:absolute;top:-26px;left:40px;background:var(--ink);color:var(--gold2);font-size:22px;font-weight:900;letter-spacing:3px;
 padding:12px 20px;border-radius:12px}
.sumi{display:flex;gap:18px;align-items:flex-start;font-size:32px;line-height:1.3;font-weight:700;padding:18px 0;border-bottom:2px dashed #e2dccd}
.sumi:last-child{border-bottom:0}
.sumi .ck{flex:none;width:46px;height:46px;border-radius:14px;background:var(--green);color:#fff;display:flex;align-items:center;justify-content:center;margin-top:-3px}
.acts{display:flex;gap:20px;margin-top:30px}
.act{flex:1;display:flex;align-items:center;gap:16px;border-radius:26px;padding:24px 26px;font-size:27px;font-weight:800;line-height:1.2;
 background:var(--ink);color:var(--perg)}
.act .t{flex:none;width:64px;height:64px;border-radius:50%;background:var(--gold2);color:var(--ink);display:flex;align-items:center;justify-content:center}
/* cta */
body.cta .ph{left:auto;width:58%;background-position:50% 20%}
body.cta .phg{background:linear-gradient(90deg,#070b15 0%,#070b15 42%,rgba(7,11,21,.75) 52%,rgba(7,11,21,0) 75%),linear-gradient(0deg,#070b15 0%,rgba(7,11,21,0) 30%)}
body.cta .main{right:370px;top:170px;bottom:150px;justify-content:center} body.cta .p{font-size:34px}
body.cta h2{font-size:64px}
.btn{display:flex;align-items:center;gap:16px;border-radius:999px;padding:22px 34px 22px 24px;font-size:29px;font-weight:800;margin-top:22px;align-self:flex-start}
.btn .t{width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none}
.btn.w{background:#25d366;color:#06281a;font-size:34px;padding:24px 38px 24px 24px;box-shadow:0 14px 34px rgba(37,211,102,.35)} .btn.w .t{background:#06281a;color:#25d366;width:64px;height:64px}
.btn.w small{display:block;font-size:18px;font-weight:800;letter-spacing:2.5px;opacity:.75;margin-bottom:2px}
.kw{display:inline-block;background:var(--gold2);color:var(--ink);font-weight:900;padding:0 .25em;border-radius:.15em;letter-spacing:1px}
.btn.f{background:var(--gold);color:var(--ink)} .btn.f .t{background:var(--ink);color:var(--gold2)}
.btn.c{background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.25);color:#fff} .btn.c .t{background:var(--gold);color:var(--ink)}
.sign{margin-top:40px;font-size:20px;color:var(--muted);line-height:1.5;font-weight:500}
.name{position:absolute;right:56px;bottom:70px;z-index:20;text-align:right}
.name b{display:block;font-family:PF;font-size:40px;font-weight:800} .name small{font-size:20px;font-weight:700;letter-spacing:2.5px;color:var(--gold)}
/* story */
body.story .main{bottom:420px} body.story .next{bottom:190px} body.story .sticker{top:200px}
body.story .phg{background:linear-gradient(180deg,rgba(7,11,21,.55) 0%,rgba(7,11,21,0) 16%,rgba(7,11,21,0) 30%,rgba(7,11,21,.85) 52%,#070b15 72%)}
/* animações (só aparecem na capa em vídeo; o 1º quadro é a capa completa) */
@keyframes kb{from{transform:scale(1)}to{transform:scale(1.12)}}
@keyframes nudge{0%,100%{transform:translateX(0)}50%{transform:translateX(12px)}}
@keyframes ring{0%{transform:scale(1);opacity:.55}100%{transform:scale(1.55);opacity:0}}
@keyframes wig{0%,100%{transform:rotate(4deg) scale(1)}50%{transform:rotate(1deg) scale(1.05)}}
@keyframes fill{from{width:0}to{width:100%}}
.anim .ph{animation:kb 8s linear forwards}
.anim .arrow svg{animation:nudge 1s ease-in-out infinite}
.anim .arrow:after{animation:ring 1.2s ease-out infinite}
.anim .sticker{animation:wig 1.6s ease-in-out infinite}
.anim .prog i.cur b{animation:fill 8s linear forwards}
.anim .hl{background-image:linear-gradient(100deg,rgba(255,255,255,0) 42%,rgba(255,255,255,.65) 50%,rgba(255,255,255,0) 58%),
 linear-gradient(180deg,transparent 0 8%,var(--gold) 8% 92%,transparent 92%);background-size:300% 100%,100% 100%;background-repeat:no-repeat;
 animation:shine 2.6s ease-in-out infinite}
@keyframes shine{0%{background-position:100% 0,0 0}55%,100%{background-position:0% 0,0 0}}
body.cover .head{text-shadow:0 2px 10px rgba(0,0,0,.8)}
"""

def md(s):
    s = re.sub(r"==(.+?)==", r'<span class="hl">\1</span>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    return s

def photo_url(p):
    ph = (REPO / p).resolve()
    if not ph.exists(): raise FileNotFoundError(f"foto não encontrada: {ph}")
    return ph.as_uri()

def page(n, inner, s, bg="dark", extra_cls="", story=False, anim=False, pre=""):
    last = n == TOTAL
    segs = "".join(f'<i class="{"on" if k < n else ("cur" if k == n else "off")}"><b></b></i>' for k in range(1, TOTAL + 1))
    if not anim: segs = segs.replace('class="cur"', 'class="on"')
    prog = "" if story else f'<div class="prog">{segs}</div>'
    stk = ""
    if s.get("sticker"):
        y = " y" if bg == "dark" and s["type"] != "cover" else ""
        stk = f'<div class="sticker{y}">{s["sticker"]}</div>'
    nxt = ""
    if not last:
        txt = s.get("next", "Continue")
        lab = "ARRASTE PARA O LADO" if s["type"] == "cover" else "NO PRÓXIMO SLIDE"
        if story: lab, txt = "POST NOVO NO PERFIL", spec.get("story_tag", "Toque em @jacksonbueno.adv para ver")
        nxt = f'<div class="next"><span><small>{lab}</small>{md(txt)}</span><div class="arrow">{icon("chevron-right", 54, 3)}</div></div>'
    wm = f'<div class="wm">{icon(s["icon"], 620, 1.4)}</div>' if s.get("icon") and s["type"] not in ("cover", "cta") else ""
    cls = " ".join(c for c in [bg if bg != "dark" else "", extra_cls, "story" if story else "", "anim" if anim else ""] if c)
    save = f'<div class="save">{icon("bookmark", 24, 2.6)}SALVE</div>' if s["type"] not in ("cta",) else ""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body class="{cls}">{pre}{wm}<div class="grain"></div>{prog}
<div class="head"><div class="who"><div class="mono">JB</div><div><b>@jacksonbueno.adv</b><small>DIREITO DO ACIDENTADO</small></div></div>{save}</div>
{stk}<div class="main">{inner}</div>{nxt}</body></html>"""

def kick(s): return f'<div class="kicker">{s["kicker"]}</div>' if s.get("kicker") else ""
def src(s): return f'<div class="src">{icon("scale", 24, 2.6)}{s["src"]}</div>' if s.get("src") else ""
def bub(name, size=50, n=None):
    badge = f'<div class="n">{n}</div>' if n else ""
    return f'<div class="bubble">{icon(name, size, 2.3)}{badge}</div>'

def render(s, n, story=False, anim=False):
    t = s["type"]; bg = s.get("bg", "dark")
    if t == "cover":
        pre = f'<div class="ph" style="background-image:url({photo_url(s["photo"])});background-position:{s.get("pos","50% 20%")}"></div><div class="phg"></div>'
        chip = f'<div class="chip">{icon("hourglass", 26, 2.4)}{s["chip"]}</div>' if s.get("chip") else ""
        sub = f'<p class="p" style="margin-top:26px">{md(s["sub"])}</p>' if s.get("sub") else ""
        return page(n, f'{kick(s)}<h1>{md(s["title"])}</h1>{sub}{chip}', s, "dark", "cover", story, anim, pre)
    if t == "big":
        ps = "".join(f'<p class="p">{md(p)}</p>' for p in s.get("paragraphs", []))
        return page(n, f'{kick(s)}<div class="bigrow"><div class="big">{s["big"]}</div><div class="bigl">{s["big_label"]}</div></div><div class="rule"></div>{ps}{src(s)}', s, bg)
    if t == "cards":
        cs = ""
        for c in s["cards"]:
            ok = c.get("ok")
            lis = "".join(f'<div class="li"><div class="ic {"y" if i["y"] else "n"}">{icon("check" if i["y"] else "x", 24, 3.4)}</div><div>{md(i["text"])}</div></div>' for i in c["items"])
            cs += f'<div class="card {"ok" if ok else "no"}"><div class="badge">{icon("check" if ok else "x", 50, 3.4)}</div><div class="code">{c["code"]}</div><div class="tag">{c["tag"]}</div>{lis}</div>'
        tip = f'<div class="tip"><div class="t">{icon("lightbulb", 44, 2.4)}</div><div>{md(s["tip"])}</div></div>' if s.get("tip") else ""
        return page(n, f'{kick(s)}<h2>{md(s["title"])}</h2><div class="cards">{cs}</div>{tip}', s, bg)
    if t in ("list", "checklist"):
        intro = f'<p class="p intro">{md(s["intro"])}</p>' if s.get("intro") else ""
        rows = ""
        for i, it in enumerate(s["items"], 1):
            b, sp = (it.get("b") or it.get("t")), (it.get("span") or it.get("small", ""))
            ic = it.get("icon", "check")
            rows += f'<div class="row">{bub(ic, 50, i if t == "list" else None)}<div><b>{md(b)}</b><span>{md(sp)}</span></div></div>'
        return page(n, f'{kick(s)}<h2>{md(s["title"])}</h2>{intro}<div class="rows">{rows}</div>{src(s)}', s, bg)
    if t == "options":
        intro = f'<p class="p intro">{md(s["intro"])}</p>' if s.get("intro") else ""
        ops = "".join(f'<div class="opt">{bub(o.get("icon","check"), 44)}<b>{o["b"]}</b><span>{md(o["span"])}</span></div>' for o in s["options"])
        warn = f'<div class="warn"><div class="t">{icon("triangle-alert", 44, 2.4)}</div><div>{md(s["warn"])}</div></div>' if s.get("warn") else ""
        return page(n, f'{kick(s)}<h2>{md(s["title"])}</h2>{intro}<div class="opts">{ops}</div>{warn}', s, bg)
    if t == "facts":
        fs = "".join(f'<div class="fact{" key" if f.get("key") else ""}">{bub(f["icon"], 42)}<div><label>{f["label"]}</label><div class="tx">{md(f["text"])}</div></div></div>' for f in s["items"])
        return page(n, f'{kick(s)}<h2>{md(s["title"])}</h2><div class="facts">{fs}</div>{src(s)}', s, bg)
    if t == "summary":
        its = "".join(f'<div class="sumi"><div class="ck">{icon("check", 28, 3.4)}</div><div>{md(x)}</div></div>' for x in s["items"])
        acts = (f'<div class="acts"><div class="act"><div class="t">{icon("bookmark", 32, 2.6)}</div><div>{s.get("save","Salve para consultar depois")}</div></div>'
                f'<div class="act"><div class="t">{icon("send", 30, 2.6)}</div><div>{s.get("share","Envie para quem precisa")}</div></div></div>')
        return page(n, f'<h2 class="sumt">{md(s["title"])}</h2><div class="sumcard"><div class="stamp">RESUMO PARA SALVAR</div>{its}</div>{acts}', s, bg)
    if t == "cta":
        pre = f'<div class="ph" style="background-image:url({photo_url(s["photo"])})"></div><div class="phg"></div>' if s.get("photo") else ""
        wa = s.get("whatsapp", "(31) 99979-2020")
        btns = (f'<div class="btn w"><div class="t">{icon("phone", 34, 2.6)}</div><div><small>WHATSAPP</small>{wa}</div></div>'
                f'<div class="btn c"><div class="t">{icon("message-circle", 30, 2.6)}</div><div>Comente <span class="kw">{s.get("keyword","DIREITO")}</span> e receba o link no direct</div></div>'
                f'<div class="btn f"><div class="t">{icon("user-plus", 30, 2.6)}</div>{s.get("follow","Siga @jacksonbueno.adv")}</div>')
        inner = (f'<h2>{md(s["title"])}</h2><p class="p">{md(s["text"])}</p>{btns}'
                 f'<div class="sign">Jackson Bueno Advogados · {OAB} · BH, interior de MG e todo o Brasil</div>')
        name = '<div class="name"><b>Dr. Jackson Bueno</b><small>ADVOGADO · ACIDENTE E DOENÇA DO TRABALHO</small></div>'
        return page(n, inner, s, "dark", "cta", story, anim, pre + name)
    raise ValueError(t)

def shot(pg, html, path, h=1350):
    f = OUT / "_tmp.html"; f.write_text(html, encoding="utf-8")
    pg.set_viewport_size({"width": 1080, "height": h})
    pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(250)
    ov = pg.evaluate("(()=>{const m=document.querySelector('.main');const r=m.getBoundingClientRect();"
                     "let mx=0;m.querySelectorAll('*').forEach(e=>{const b=e.getBoundingClientRect();mx=Math.max(mx,b.bottom)});"
                     "return Math.round(Math.max(m.scrollHeight-m.clientHeight, mx-r.bottom, r.top<170?170-r.top:0))})()")
    pg.screenshot(path=str(path)); f.unlink()
    return ov

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=["--allow-file-access-from-files"])
    pg = b.new_page()
    for i, s in enumerate(SL, 1):
        png = OUT / f"slide{i}.png"
        ov = shot(pg, render(s, i), png)
        if ov > 2: print(f"AVISO: slide {i} transborda {ov}px — encurte o texto")
        Image.open(png).convert("RGB").save(OUT / f"slide{i}.jpg", "JPEG", quality=92); png.unlink()
    if spec.get("story", True):
        png = OUT / "story.png"; shot(pg, render(SL[0], 1, story=True), png, 1920)
        Image.open(png).convert("RGB").save(OUT / "story.jpg", "JPEG", quality=92); png.unlink()
    # capa em vídeo: quadros com as animações CSS pausadas em cada instante
    if spec.get("video_cover", True) and not SEM_VIDEO and shutil.which("ffmpeg"):
        fr = OUT / "_frames"; fr.mkdir(exist_ok=True)
        FPS, SECS = 30, 8
        f = OUT / "_tmp.html"; f.write_text(render(SL[0], 1, anim=True), encoding="utf-8")
        pg.set_viewport_size({"width": 1080, "height": 1350}); pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        for k in range(FPS * SECS):
            pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={k * 1000 / FPS}}})")
            pg.screenshot(path=str(fr / f"f{k:04d}.png"), type="png")
        f.unlink()
        wav = OUT / "_trilha.wav"
        subprocess.run([sys.executable, str(BASE / "trilha.py"), "--so-audio", str(wav), spec.get("seed", OUT.name), str(SECS)], check=True, capture_output=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(fr / "f%04d.png"), "-i", str(wav),
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS),
                        "-c:a", "aac", "-b:a", "160k", "-af", f"afade=t=out:st={SECS-1.2}:d=1.2", "-shortest", "-movflags", "+faststart",
                        str(OUT / "cover.mp4")], check=True)
        shutil.rmtree(fr); wav.unlink()
        print("capa em vídeo:", OUT / "cover.mp4")
    b.close()
print("ok", TOTAL, OUT)
