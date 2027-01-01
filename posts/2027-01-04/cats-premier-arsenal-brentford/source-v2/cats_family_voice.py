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


os.makedirs(OUT + "/takes", exist_ok=True)
opts=[(1.1,1.26),(1.15,1.26),(1.05,1.26),(1.1,1.3),(1.2,1.26)]
for i,(sp,p) in enumerate(opts):
    a = take("B", "You've met one bee, darling.", "bm_fable", sp, p)
    b = take("B", "Now meet the family!", "bm_fable", sp, p)
    sf.write(f"{OUT}/takes/B_line14fam_v{i}.wav", np.concatenate([a, np.zeros(int(.3 * R), np.float32), b]), R)
    print("B 14fam", i, round((len(a)+len(b))/R+.3,2), flush=True)
