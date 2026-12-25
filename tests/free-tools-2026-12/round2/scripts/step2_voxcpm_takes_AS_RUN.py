# 5 takes x 3 invented voices x 2 text versions, then Whisper read-back scoring. No reference audio, no cloning.
import os, time, json, random, difflib, re, gc
import numpy as np, torch, soundfile as sf, librosa
OUT = os.path.expanduser("~/free-tools-test/results2/voice"); os.makedirs(OUT, exist_ok=True)
BODY = "หก ศึกชิงแชมป์โลก ชกวันไหน ดูช่องไหน ดูได้ที่ "
TEXTS = {"A_url_as_written": BODY + "eventglobe.app", "B_url_in_thai": BODY + "อีเว้นท์โกลบ ดอท แอพ"}
VOICES = {
    "confident_young_man": "(A confident young man, clear steady voice, Thai speaker)",
    "warm_young_woman": "(A warm young woman, friendly bright voice, Thai speaker)",
    "energetic_sports_presenter": "(An energetic sports presenter, excited fast-paced announcer voice, Thai speaker)",
}
SEEDS = [11, 22, 33, 44, 55]
from voxcpm import VoxCPM
model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False); sr = model.tts_model.sample_rate
runs = []
for tname, text in TEXTS.items():
    for vname, desc in VOICES.items():
        for seed in SEEDS:
            random.seed(seed); np.random.seed(seed); torch.manual_seed(seed); torch.cuda.manual_seed_all(seed)
            t = time.time(); wav = model.generate(text=desc + text, cfg_value=2.0, inference_timesteps=10)
            p = f"{OUT}/{tname}__{vname}__seed{seed}.wav"; sf.write(p, wav, sr)
            runs.append({"text_version": tname, "voice": vname, "seed": seed, "prompt": desc + text, "file": os.path.basename(p),
                         "audio_seconds": round(len(wav)/sr, 2), "seconds": round(time.time()-t, 1)})
del model; gc.collect(); torch.cuda.empty_cache()
from transformers import pipeline
asr = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo", dtype=torch.float16, device="cuda")
norm = lambda s: re.sub(r"[\s\.\-,]", "", s.lower()).replace("6", "หก")
target_body = norm(BODY)
for r in runs:
    y, _ = librosa.load(f"{OUT}/{r[file]}", sr=16000)
    txt = asr({"raw": y, "sampling_rate": 16000}, generate_kwargs={"language": "th", "task": "transcribe"})["text"].strip()
    n = norm(txt); cut = n.find("ดูได้ที่"); body = n[:cut+8] if cut >= 0 else n[:len(target_body)]
    r["heard"] = txt
    r["body_score"] = round(difflib.SequenceMatcher(None, target_body, body).ratio(), 3)
    r["six_ok"] = n.startswith("หก")
    tail = n[cut+8:] if cut >= 0 else n
    r["url_ok"] = ("eventglobe" in tail) or ("อีเว้นท์โกลบ" in tail) or ("อีเวนต์โกลบ" in tail) or ("อีเว้นโกลบ" in tail)
    r["too_long"] = r["audio_seconds"] > 6.5
    r["score"] = r["body_score"] + 0.3*r["six_ok"] + 0.3*r["url_ok"] - 1.0*r["too_long"]
json.dump(runs, open(f"{OUT}/takes.json", "w"), indent=1, ensure_ascii=False)
for r in sorted(runs, key=lambda r: (r["text_version"], r["voice"], -r["score"])):
    print(f"{r[text_version][:1]} {r[voice][:12]:12} s{r[seed]} {r[audio_seconds]:4}s score={r[score]:.2f} six={int(r[six_ok])} url={int(r[url_ok])} | {r[heard]}")
