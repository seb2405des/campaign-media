# Cats Premier: a studio audience made from many Kokoro voices (laughs, ooh, boos, one late laugh). 1 Jan 2027.
import os, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
R = 24000
FF = os.path.expanduser("~/free-tools-test/filmenv/bin/ffmpeg")
M = os.path.expanduser("~/free-tools-test/kokoro/models/")
k = Kokoro(M + "kokoro-v1.0.onnx", M + "voices-v1.0.bin")
OUT = "/mnt/c/Users/sebde/AppData/Local/Temp/claude/s/304908462082/scratchpad/campaign-media/posts/2027-01-04/cats-premier-arsenal-brentford/source-v2/sfx"
os.makedirs(OUT, exist_ok=True)
VO = [v for v in k.get_voices() if v[:2] in ("af", "am", "bf", "bm")]
rng = np.random.default_rng(7)


def ff(a, f):
    sf.write("/tmp/ca.wav", a, R)
    subprocess.run([FF, "-y", "-v", "error", "-i", "/tmp/ca.wav", "-af", f, "-ar", str(R), "/tmp/cb.wav"], check=True)
    return sf.read("/tmp/cb.wav", dtype="float32")[0]


def say(t, v, s):
    a, _ = k.create(t, voice=v, speed=s, lang="en-us" if v[0] == "a" else "en-gb")
    n = np.where(np.abs(a) > .004)[0]
    return a[n[0]:n[-1]] if len(n) else a


def crowd(texts, n, dur, spread, name, vol=1.0):
    o = np.zeros(int(dur * R), np.float32)
    for i in range(n):
        v = VO[rng.integers(len(VO))]
        a = say(texts[rng.integers(len(texts))], v, float(rng.uniform(.9, 1.25)))
        a = ff(a, f"rubberband=pitch={rng.uniform(.85, 1.2):.3f}")
        a = a / (np.abs(a).max() + 1e-6) * rng.uniform(.3, .7)
        j = int(rng.uniform(0, spread) * R)
        a = a[:len(o) - j]
        o[j:j + len(a)] += a
    o = ff(o, "aecho=0.8:0.7:40|75|110:0.35|0.25|0.18,highpass=f=150,lowpass=f=7000")
    f = np.linspace(1, 0, int(.35 * R))
    o[-len(f):] *= f
    o = o / (np.abs(o).max() + 1e-6) * .8 * vol
    sf.write(f"{OUT}/{name}.wav", o, R)
    print(name, round(len(o) / R, 2), flush=True)


crowd(["Ha ha ha ha!", "Ha ha ha!", "Hahaha!", "Ha! Ha ha!", "Ho ho ho!", "He he he he!"], 16, 1.6, .35, "laugh_big")
crowd(["Ha ha!", "Ha ha ha!", "He he!", "Ha!"], 8, 1.1, .25, "laugh_small", .8)
crowd(["Ooooooh!", "Oooooh!", "Ooooh!"], 14, 1.3, .2, "ooh")
crowd(["Boooooo!", "Booooo!", "Boooo!"], 12, 1.4, .25, "boo")
a = say("Ha. Ha. Ha.", "am_adam", .8)
sf.write(f"{OUT}/late_laugh.wav", a / np.abs(a).max() * .6, R)
print("late_laugh", round(len(a) / R, 2))
