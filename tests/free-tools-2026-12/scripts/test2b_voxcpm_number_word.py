import os, time, json, random
import numpy as np, torch, soundfile as sf
from voxcpm import VoxCPM
OUT = os.path.expanduser("~/free-tools-test/results/voice/extra_number_as_word")
TEXT = "หก ศึกชิงแชมป์โลก ชกวันไหน ดูช่องไหน ดูได้ที่ eventglobe.app"
VOICES = {  # invented voices, described in words only; no reference audio, no cloning
    "confident_young_man": "(A confident young man, clear steady voice, Thai speaker)",
    "warm_young_woman": "(A warm young woman, friendly bright voice, Thai speaker)",
    "energetic_sports_presenter": "(An energetic sports presenter, excited fast-paced announcer voice, Thai speaker)",
}
SEED = 2512
t0 = time.time()
model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
log = {"text": TEXT, "load_seconds": round(time.time() - t0, 1), "seed": SEED, "cfg_value": 2.0, "inference_timesteps": 10, "runs": []}
for name, desc in VOICES.items():
    random.seed(SEED); np.random.seed(SEED); torch.manual_seed(SEED); torch.cuda.manual_seed_all(SEED)
    torch.cuda.reset_peak_memory_stats()
    t = time.time()
    wav = model.generate(text=desc + TEXT, cfg_value=2.0, inference_timesteps=10)
    el = round(time.time() - t, 1)
    path = os.path.join(OUT, f"{name}.wav")
    sf.write(path, wav, model.tts_model.sample_rate)
    run = {"voice": name, "prompt": desc + TEXT, "seconds": el, "audio_seconds": round(len(wav) / model.tts_model.sample_rate, 2),
           "torch_peak_alloc_MiB": round(torch.cuda.max_memory_allocated() / 2**20), "file": path}
    log["runs"].append(run); print(json.dumps(run, ensure_ascii=False), flush=True)
json.dump(log, open(os.path.join(OUT, "run_log.json"), "w"), indent=2, ensure_ascii=False)
print("DONE")
