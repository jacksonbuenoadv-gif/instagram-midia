"""Gera a narração de linhas.json (na pasta atual) em audio/bNN.wav com as vozes sintéticas do reels.py.
Uso: REELS_VOZ_EXAG=0.5 REELS_VOZ_CFG=0.5 python3 voz.py   (rodar dentro da pasta do episódio)"""
import sys, json, os
REPO = os.environ.get("REPO", "/home/claude/instagram-midia")
sys.path.insert(0, REPO + "/ferramentas/reels")
os.environ.setdefault("REELS_VOZ_EXAG", "0.5"); os.environ.setdefault("REELS_VOZ_CFG", "0.5")
import reels
os.makedirs(reels.WORK, exist_ok=True); os.makedirs("audio", exist_ok=True)
FALADO = {"RH": "érre agá"}   # siglas que o reels.speakable ainda não cobre
for i, (v, t) in enumerate(json.load(open("linhas.json"))):
    out = f"audio/b{i:02d}.wav"
    if os.path.exists(out): continue
    for a, b in FALADO.items(): t = t.replace(a, b)
    reels.tts(reels.speakable(t), out, expected=t, voz=v); print("OK", i, reels.dur_of(out), flush=True)
