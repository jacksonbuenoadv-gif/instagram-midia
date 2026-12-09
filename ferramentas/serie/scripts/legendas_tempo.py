import json, subprocess
from faster_whisper import WhisperModel
L = json.load(open("linhas.json"))
m = WhisperModel("small", device="cpu", compute_type="int8")
B = []
for i, (v, t) in enumerate(L):
    p = f"audio/b{i:02d}.wav"
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
    import soundfile as sf; subprocess.run(["ffmpeg","-y","-loglevel","error","-i",p,"-ar","16000","-ac","1","/tmp/a16.wav"],check=True); a,_=sf.read("/tmp/a16.wav",dtype="float32")
    segs, _ = m.transcribe(a, language="pt", word_timestamps=True, initial_prompt=t)
    ww = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    # usa o texto do roteiro para as legendas, com os tempos do reconhecimento (alinhando pela posição)
    tw = t.split(); words = []
    for k, w in enumerate(tw):
        j = min(len(ww) - 1, int(k * len(ww) / len(tw)))
        # procura a palavra reconhecida mais parecida ao redor
        best = j
        import difflib, unicodedata
        def n(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalnum() and unicodedata.category(c) != "Mn")
        sc = -1
        for jj in range(max(0, j - 3), min(len(ww), j + 4)):
            r = difflib.SequenceMatcher(None, n(w), n(ww[jj][0])).ratio()
            if r > sc: sc, best = r, jj
        words.append([w, ww[best][1], ww[best][2]])
    for k in range(1, len(words)):   # garante ordem crescente
        if words[k][1] < words[k - 1][1]: words[k][1] = words[k - 1][2]; words[k][2] = max(words[k][2], words[k][1] + 0.1)
    B.append(dict(file=p, dur=dur, words=words, speaker=v)); print(i, dur, [w[0] + "@%.1f" % w[1] for w in words])
json.dump(B, open("beats.json", "w"), ensure_ascii=False)
