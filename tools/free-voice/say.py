"""Free English narrator for a clip. No graphics card, no credits.

  python3 say.py lines.json af_heart voice.wav

lines.json: {"length": 21.1, "lines": [{"at": 0.1, "max": 2.35, "say": "Six title fights."}, ...]}
  at  = second the line starts    max = longest it may last (the voice speeds up to fit, 1.4x at most)
Write a name the way it sounds if the voice gets it wrong: "Eenoway" for Inoue.
Needs kokoro-v1.0.onnx and voices-v1.0.bin in this folder (see README.md)."""
import json, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
spec, voice, out = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3]
k, rate = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin"), 24000
track, late = np.zeros(int(spec["length"] * rate), np.float32), 0
for l in spec["lines"]:
    speed = 1.05
    while True:
        a, _ = k.create(l["say"], voice=voice, speed=speed, lang=spec.get("lang", "en-us"))
        n = np.where(np.abs(a) > .01)[0]; a = a[max(0, n[0] - 240):n[-1] + 900]
        if len(a) / rate <= l["max"] or speed >= 1.4: break
        speed += .05
    if len(a) / rate > l["max"]: late += 1
    i = int(l["at"] * rate); e = min(len(track), i + len(a)); track[i:e] += a[:e - i]
    print(f'{l["at"]:6.2f}s  {len(a)/rate:4.2f}s  x{speed:.2f}  {"TOO LONG  " if len(a)/rate > l["max"] else ""}{l["say"]}')
sf.write(out, track, rate); sys.exit(1 if late else 0)
