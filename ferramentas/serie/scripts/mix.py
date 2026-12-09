import json, sys, subprocess, numpy as np, wave
import os; sys.path.insert(0, os.environ.get("REPO", "/home/claude/instagram-midia") + "/ferramentas")
from trilha import trilha
SR = 44100
tl = json.load(open("out/timeline.json")); T = tl["total"]; n = int(T * SR)
def ww(p, a):
    a = np.clip(a, -1, 1)
    with wave.open(p, "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((a * 32767).astype(np.int16).tobytes())
mus, _ = trilha(T, (sys.argv[1] if len(sys.argv) > 1 else "reels-personagem")); mus = np.resize(mus, n); mus = mus / (np.abs(mus).max() or 1) * 0.8
fade = int(1.5 * SR); mus[-fade:] *= np.linspace(1, 0, fade)
sfx = np.zeros(n); rng = np.random.default_rng(2)
def add(sig, t):
    s = int(t * SR); e = min(n, s + len(sig))
    if 0 <= s < n: sfx[s:e] += sig[:e - s]
def tt(sec): return np.arange(int(sec * SR)) / SR
for kind, t in tl["events"]:
    if kind == "whoosh":
        L = int(0.35 * SR); x = rng.standard_normal(L); y = np.convolve(x, np.ones(6) / 6, "same") - np.convolve(x, np.ones(40) / 40, "same")
        add(y * np.sin(np.pi * np.linspace(0, 1, L)) ** 2 * 0.5, t - 0.2)
    elif kind == "pop":
        u = tt(0.12); add(np.sin(2 * np.pi * (500 + 900 * u / 0.12) * u) * np.exp(-u * 35) * 0.5, t)
    elif kind == "ding":
        u = tt(0.5); add((np.sin(2 * np.pi * 1320 * u) + 0.5 * np.sin(2 * np.pi * 1980 * u)) * np.exp(-u * 9) * 0.3, t)
    elif kind == "thump":
        u = tt(0.5); add(np.sin(2 * np.pi * (50 + 90 * np.exp(-u * 25)) * u) * np.exp(-u * 7) * 1.0, t)
        x = rng.standard_normal(int(0.08 * SR)) * np.exp(-tt(0.08) * 40) * 0.4; add(x, t)
    elif kind == "crash":
        u = tt(0.9); x = rng.standard_normal(len(u)) * np.exp(-u * 5) * 0.7
        x = x + np.sin(2 * np.pi * (45 + 80 * np.exp(-u * 20)) * u) * np.exp(-u * 5) * 0.9
        u2 = tt(0.4); sk = np.sin(2 * np.pi * (900 - 500 * u2) * u2) * 0.25 * np.sin(np.pi * u2 / 0.4)
        add(sk, t - 0.4); add(x, t)
ww("out/music.wav", mus); ww("out/sfx.wav", np.clip(sfx, -1, 1))
ins, flt = [], []
for k, b in enumerate(tl["beats"]):
    ins += ["-i", b["file"]]; ms = int((b["start"] + tl["off"]) * 1000); flt.append(f"[{k}:a]aresample=44100,adelay={ms}|{ms}[v{k}]")
K = len(tl["beats"])
fc = ";".join(flt) + ";" + "".join(f"[v{k}]" for k in range(K)) + f"amix=inputs={K}:normalize=0,apad,atrim=0:{T}[a]"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", fc, "-map", "[a]", "-ac", "1", "out/voice.wav"], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "out/video.mp4", "-i", "out/voice.wav", "-i", "out/music.wav", "-i", "out/sfx.wav", "-filter_complex",
    "[1:a]highpass=f=80,acompressor=threshold=-18dB:ratio=3,volume=1.7,aformat=channel_layouts=stereo,asplit[v1][v2];"
    "[2:a]volume=0.35,aformat=channel_layouts=stereo[m];[m][v1]sidechaincompress=threshold=0.05:ratio=3:attack=20:release=600[md];"
    "[3:a]volume=0.35,aformat=channel_layouts=stereo[s];[md][v2][s]amix=inputs=3:normalize=0,alimiter=limit=0.95[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", "out/reel.mp4"], check=True)
print("ok")
