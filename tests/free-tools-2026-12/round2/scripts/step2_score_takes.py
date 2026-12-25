# Score the VoxCPM2 takes by reading them back with Whisper large-v3-turbo.
import os, json, glob, re, difflib
import torch, librosa, soundfile as sf
from transformers import pipeline

OUT = os.path.expanduser("~/free-tools-test/results2/voice")
BODY = "หก ศึกชิงแชมป์โลก ชกวันไหน ดูช่องไหน ดูได้ที่ "
TEXTS = {"A_url_as_written": BODY + "eventglobe.app", "B_url_in_thai": BODY + "อีเว้นท์โกลบ ดอท แอพ"}
VOICES = {
    "confident_young_man": "(A confident young man, clear steady voice, Thai speaker)",
    "warm_young_woman": "(A warm young woman, friendly bright voice, Thai speaker)",
    "energetic_sports_presenter": "(An energetic sports presenter, excited fast-paced announcer voice, Thai speaker)",
}

def norm(s):
    return re.sub(r"[\s\.\-,]", "", s.lower()).replace("6", "หก")

target_body = norm(BODY)
asr = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo", dtype=torch.float16, device="cuda")
runs = []
for path in sorted(glob.glob(f"{OUT}/*__*__seed*.wav")):
    name = os.path.basename(path)
    tver, voice, seed = name[:-4].split("__")
    info = sf.info(path)
    y, _ = librosa.load(path, sr=16000)
    heard = asr({"raw": y, "sampling_rate": 16000}, generate_kwargs={"language": "th", "task": "transcribe"})["text"].strip()
    n = norm(heard)
    cut = n.find("ดูได้ที่")
    body = n[:cut + 8] if cut >= 0 else n[:len(target_body)]
    tail = n[cut + 8:] if cut >= 0 else n
    r = {
        "text_version": tver, "voice": voice, "seed": int(seed[4:]), "file": name,
        "prompt": VOICES[voice] + TEXTS[tver], "audio_seconds": round(info.duration, 2), "heard": heard,
        "body_score": round(difflib.SequenceMatcher(None, target_body, body).ratio(), 3),
        "six_ok": n.startswith("หก"),
        "url_ok": any(k in tail for k in ("eventglobe", "อีเว้นท์โกลบ", "อีเวนต์โกลบ", "อีเว้นโกลบ", "อีเวนท์โกลบ")),
        "too_long": info.duration > 6.5,
    }
    r["score"] = round(r["body_score"] + 0.3 * r["six_ok"] + 0.3 * r["url_ok"] - 1.0 * r["too_long"], 3)
    runs.append(r)

json.dump(runs, open(f"{OUT}/takes_scored.json", "w"), indent=1, ensure_ascii=False)
for r in sorted(runs, key=lambda r: (r["text_version"], r["voice"], -r["score"])):
    print(f"{r['text_version'][0]} {r['voice'][:12]:12} s{r['seed']} {r['audio_seconds']:5}s score={r['score']:.2f} "
          f"six={int(r['six_ok'])} url={int(r['url_ok'])} | {r['heard']}")
