# uso: split.py <dir_episodio>  (dir tem voz.wav, linhas.json) -> audio/bNN.wav + beats.json
import json, sys, os, re, subprocess, difflib, unicodedata, numpy as np, soundfile as sf
d = sys.argv[1]; os.chdir(d); os.makedirs("audio", exist_ok=True)
L = json.load(open("linhas.json"))
REP = {"RH":"érre agá","CAT":"Cate","EPI":"é pê í","INSS":"I N S S","B91":"bê noventa e um","B31":"bê trinta e um","FGTS":"F G T S","SAMU":"Samu","SUS":"Sus","BO":"bê ó","CLT":"cê éle tê"}
def spoken(w):
    core = re.sub(r"[^\wÀ-ÿ]", "", w); pre = w[:len(w)-len(w.lstrip("¿("))]
    return REP.get(core, w)
def n(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalnum() and unicodedata.category(c) != "Mn")
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","voz.wav","-ar","16000","-ac","1","/tmp/a16.wav"],check=True)
a16,_ = sf.read("/tmp/a16.wav", dtype="float32")
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
segs,_ = m.transcribe(a16, language="pt", word_timestamps=True, initial_prompt=" ".join(L))
rec = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
# tokens falados por linha
tok = []; lineof = []; disp = []   # disp: (linha, palavra, i0, i1) tokens
for li, t in enumerate(L):
    for w in t.split():
        sp = spoken(w).split(); i0 = len(tok)
        for s in sp: tok.append(s); lineof.append(li)
        disp.append((li, w, i0, len(tok)-1))
A = [n(x) for x in tok]; Bn = [n(r[0]) for r in rec]
sm = difflib.SequenceMatcher(None, A, Bn, autojunk=False)
mp = {}
for blk in sm.get_matching_blocks():
    for k in range(blk.size): mp[blk.a+k] = blk.b+k
print("casados", len(mp), "de", len(A), "reconhecidos", len(rec))
# tempo por token: interpolar os não casados
ts = [None]*len(A)
for i,j in mp.items(): ts[i] = (rec[j][1], rec[j][2])
known = [i for i in range(len(A)) if ts[i]]
for i in range(len(A)):
    if ts[i]: continue
    lo = max([k for k in known if k < i] or [None], key=lambda x: -1 if x is None else x) if any(k < i for k in known) else None
    hi = min([k for k in known if k > i] or [None], key=lambda x: 10**9 if x is None else x) if any(k > i for k in known) else None
    if lo is None: ts[i] = (0, 0.2)
    elif hi is None: ts[i] = (ts[lo][1] + 0.05*(i-lo), ts[lo][1] + 0.05*(i-lo) + 0.2)
    else:
        f = (i-lo)/(hi-lo); s0 = ts[lo][1]; e0 = ts[hi][0]; ts[i] = (s0 + (e0-s0)*(i-lo)/(hi-lo+0.0001) , s0 + (e0-s0)*(i-lo+0.8)/(hi-lo+0.0001))
# limites de linha
dur = len(sf.read("voz.wav", dtype="float32")[0]) / sf.read("voz.wav", dtype="float32")[1] if False else float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","voz.wav"]))
first = {}; last = {}
for i,li in enumerate(lineof): first.setdefault(li, i); last[li] = i
cut = [0.0]
for li in range(1, len(L)):
    e = ts[last[li-1]][1]; s = ts[first[li]][0]
    cut.append(max(e, min(s, (e+s)/2)))   # meio da pausa
cut.append(dur)
data, sr = sf.read("voz.wav", dtype="float32")
B = []
for li in range(len(L)):
    s0, s1 = cut[li], cut[li+1]
    # pequena margem no início para não cortar consoante
    seg = data[int(s0*sr):int(s1*sr)]
    p = f"audio/b{li:02d}.wav"; sf.write(p, seg, sr)
    words = [[w, max(0, ts[i0][0]-s0), max(0.1, ts[i1][1]-s0)] for (l,w,i0,i1) in disp if l == li]
    for k in range(1, len(words)):
        if words[k][1] < words[k-1][1]: words[k][1] = words[k-1][2]
        words[k][2] = max(words[k][2], words[k][1]+0.1)
    B.append(dict(file=p, dur=len(seg)/sr, words=words, speaker="x")); print(li, round(s1-s0,2), words[0][0], "@%.2f"%words[0][1], "…", words[-1][0], "@%.2f"%words[-1][1])
json.dump(B, open("beats.json","w"), ensure_ascii=False)
