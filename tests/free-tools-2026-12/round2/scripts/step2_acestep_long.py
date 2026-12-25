import os, sys, time, json, torch
REPO = os.path.expanduser("~/free-tools-test/ACE-Step-1.5")
sys.path.insert(0, REPO)
from acestep.handler import AceStepHandler
from acestep.llm_inference import LLMHandler
from acestep.inference import GenerationParams, GenerationConfig, generate_music

PROMPT = ("Instrumental, no vocals. Dark cinematic sports trailer, 100 BPM, minor key. Starts on one low sustained "
          "tension note, a single deep impact at 2 seconds, then a clean heavy beat with sub bass and tight drums. "
          "Confident, modern, minimal. Clear ending.")
SEEDS = [int(s) for s in sys.argv[2].split(",")]
OUT = os.path.expanduser(sys.argv[3])
log = {"prompt": PROMPT, "dit": "acestep-v15-turbo (2B)", "lm": "acestep-5Hz-lm-0.6B", "backend": "pt", "runs": []}

t0 = time.time()
dit = AceStepHandler()
msg, ok = dit.initialize_service(project_root=REPO, config_path="acestep-v15-turbo", device="cuda", offload_to_cpu=False)
assert ok, msg
llm = LLMHandler()
msg, ok = llm.initialize(checkpoint_dir=os.path.join(REPO, "checkpoints"), lm_model_path="acestep-5Hz-lm-0.6B",
                         backend="pt", device="cuda", offload_to_cpu=False, dtype=None)
assert ok, msg
log["load_seconds"] = round(time.time() - t0, 1)

for seed in SEEDS:
    torch.cuda.reset_peak_memory_stats()
    params = GenerationParams(task_type="text2music", thinking=True, caption=PROMPT, lyrics="[Instrumental]",
                              instrumental=True, bpm=100, duration=int(sys.argv[1]), inference_steps=8, guidance_scale=1.0, seed=seed)
    cfg = GenerationConfig(batch_size=1, audio_format="wav", use_random_seed=False, seeds=[seed])
    d = os.path.join(OUT, f"seed{seed}")
    os.makedirs(d, exist_ok=True)
    t = time.time()
    r = generate_music(dit, llm, params=params, config=cfg, save_dir=d)
    el = round(time.time() - t, 1)
    run = {"seed": seed, "seconds": el, "ok": r.success,
           "torch_peak_alloc_MiB": round(torch.cuda.max_memory_allocated() / 2**20),
           "files": [a.get("path") for a in (r.audios or [])],
           "key": [a.get("key") for a in (r.audios or [])], "error": None if r.success else str(r.status_message)}
    log["runs"].append(run)
    print(json.dumps(run), flush=True)

json.dump(log, open(os.path.join(OUT, "run_log.json"), "w"), indent=2, default=str)
print("DONE")
