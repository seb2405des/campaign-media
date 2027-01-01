# Cats Premier v2: Smugsy and Bins with the cats' own Kokoro settings (source/voice3.py), plus variants of the weak lines. 1 Jan 2027.
import os, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
R = 24000
FF = os.path.expanduser("~/free-tools-test/filmenv/bin/ffmpeg")
M = os.path.expanduser("~/free-tools-test/kokoro/models/")
k = Kokoro(M + "kokoro-v1.0.onnx", M + "voices-v1.0.bin")
OUT = "/mnt/c/Users/sebde/AppData/Local/Temp/claude/s/304908462082/scratchpad/campaign-media/posts/2027-01-04/cats-premier-arsenal-brentford/source-v2/voice"


def ff(a, f):
    sf.write("/tmp/ka.wav", a, R)
    subprocess.run([FF, "-y", "-v", "error", "-i", "/tmp/ka.wav", "-af", f, "-ar", str(R), "/tmp/kb.wav"], check=True)
    return sf.read("/tmp/kb.wav", dtype="float32")[0]


def squeeze(a, keep=.13):
    e = np.convolve(np.abs(a), np.ones(480) / 480, "same") < .006
    out = []
    i = 0
    while i < len(a):
        j = i
        while j < len(a) and e[j] == e[i]:
            j += 1
        seg = a[i:j]
        m = int(keep * R)
        if e[i] and len(seg) > m:
            seg = np.concatenate([seg[:m // 2], seg[-(m - m // 2):]])
        out.append(seg)
        i = j
    return np.concatenate(out)


def take(w, t, v, s, p):
    a, _ = k.create(t, voice=v, speed=s, lang="en-gb", trim=False)
    n = np.where(np.abs(a) > .006)[0]
    a = squeeze(a[max(0, n[0] - 700):n[-1] + 700])
    a = ff(a, f"rubberband=pitch={p}:formant=shifted")
    if w == "S":
        a = ff(a, "highpass=f=180,equalizer=f=1300:t=q:w=1.2:g=6")
    if w == "B":
        x = np.arange(len(a)) / R
        a = a / np.abs(a).max()
        a = ff(np.tanh(2.2 * a * (1 + .25 * np.sign(np.sin(2 * np.pi * 74 * x)))).astype("float32"),
               "highpass=f=160,equalizer=f=2200:t=q:w=1:g=4,lowpass=f=6800")
    return a / np.sqrt((a[np.abs(a) > .02] ** 2).mean()) * .13


J = [("S", "01", "Brentford have brought bees to a cat fight.", "bf_emma", 1.15, 1.26),
     ("B", "03", "Yeah. We held you one-one last month.", "bm_fable", 1.3, 1.3),
     ("S", "04", "People hold me too. Then they bleed.", "bf_emma", 1.15, 1.34),
     ("S", "06", "Lunch.", "bf_emma", 1.15, 1.3),
     ("B", "08", "Gunners. Who lost a shootout.", "bm_fable", 1.3, 1.3),
     ("S", "10", "Champions League final, darling. You watched from a bin.", "bf_emma", 1.15, 1.34)]
for w, l, t, v, s, p in J:
    sf.write(f"{OUT}/{w}_line{l}.wav", take(w, t, v, s, p), R)
    print(w, l, flush=True)

V = {"11": ("B", "This bin won four-nil at Manchester United!",
            [("bm_fable", 1.1, 1.3), ("bm_fable", 1.0, 1.3), ("bm_fable", 1.1, 1.22), ("bm_fable", 1.0, 1.22), ("bm_fable", .95, 1.26)]),
     "14": ("B", "Took me seven tries to kill your sofa. Tuesday? Number seven!",
            [("bm_fable", 1.3, 1.3), ("bm_fable", 1.2, 1.3), ("bm_fable", 1.15, 1.22), ("bm_fable", 1.1, 1.26), ("bm_fable", 1.2, 1.22)])}
os.makedirs(OUT + "/takes", exist_ok=True)
for l, (w, t, opts) in V.items():
    for i, (v, s, p) in enumerate(opts):
        sf.write(f"{OUT}/takes/{w}_line{l}_v{i}.wav", take(w, t, v, s, p), R)
        print(w, l, i, flush=True)

# line 13: a clear stop before "Even mice learn."
for i, (s, gap) in enumerate([(1.05, .45), (1.1, .45), (1.05, .6)]):
    a = take("S", "Six visits to the Emirates. No wins.", "bf_emma", s, 1.34)
    b = take("S", "Even mice learn.", "bf_emma", s, 1.34)
    sf.write(f"{OUT}/takes/S_line13_v{i}.wav", np.concatenate([a, np.zeros(int(gap * R), np.float32), b]), R)
    print("S 13", i, flush=True)
