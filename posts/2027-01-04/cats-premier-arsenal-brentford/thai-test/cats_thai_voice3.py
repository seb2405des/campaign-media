# CATS PREMIER THAI VOICES, round 3 (#2424): C = "three clear characters", D = "completely mad".
# New voice designs (the acting), new takes per version (other seeds), then each take is moved to its
# target median pitch (measured with pyin, one fixed ratio for the whole line so Thai tones keep their shape),
# tempo per character, character filters. Whisper read-back after the effect; measured medians in the json.
import os, json, random, re, difflib, gc, subprocess, numpy as np, torch, soundfile as sf, librosa
OUT = os.path.expanduser("~/free-tools-test/agent1/cats/thai3"); os.makedirs(OUT + "/raw", exist_ok=True)
FF = os.path.expanduser("~/free-tools-test/filmenv/bin/ffmpeg")
if not os.path.exists(FF):
    import imageio_ffmpeg; FF = imageio_ffmpeg.get_ffmpeg_exe()
R = 24000
DESC = {
 "C": {
  "S": "(A snooty, very posh older society lady voice actress playing a haughty cat, slow and bored, nose in the air, she sings and drags out the last syllable of her words, a tiny disdainful sniff before she speaks, clear central Thai)",
  "B": "(A very hoarse, raspy, out of breath street tough voice actor, talks much too fast, half shouting, his voice cracks, rough and gravelly, clear central Thai)",
  "F": "(A huge, deep, booming boxing ring announcer voice, he rolls and stretches the first word absurdly long like announcing a fighter, then suddenly drops into a flat, bored mumble, clear central Thai)"},
 "D": {
  "S": "(A tiny, spoiled, bratty little princess voice, very quick, sharp and clipped, impatient, snapping every word, clear central Thai)",
  "B": "(A croaky little troublemaker voice, mischievous, giggles nervously before he speaks, sneaky and squeaky-croaky, choppy rhythm, clear central Thai)",
  "F": "(An extremely deep, very slow, sleepy, heavy bass voice, every word slow and drawn out, calm and ponderous, clear central Thai)"}}
TARGET = {"C": {"S": 340, "B": 215, "F": 108}, "D": {"S": 455, "B": 265, "F": 82}}
TEMPO = {"C": {"S": 0.95, "B": 1.12, "F": 1.0}, "D": {"S": 1.12, "B": 1.0, "F": 0.82}}
SEEDS = {"C": [11, 22, 33, 44, 55], "D": [66, 77, 88, 99, 111]}
L1 = "เบรนท์ฟอร์ด ส่งฝูงผึ้ง มาสู้กับแมว"
LINES = [("01", "S", L1, [L1, "เบรนท์ฟอร์ด ส่งฝูง ผึ้ง! มาสู้กับแมว"]),
         ("02", "F", "ไอ้ถัง! มีอะไรจะสั่งเสียไหม", {"C": ["ไอ้ถังงงงงง! มีอะไรจะสั่งเสียไหม", "ไอ้ถัง! มีอะไรจะสั่งเสียไหม"], "D": ["ไอ้ถัง! มีอะไรจะสั่งเสียไหม"]}),
         ("03", "B", "มี! เดือนที่แล้ว เรายันเสมอ 1-1 ไง", ["มี! เดือนที่แล้ว เรายันเสมอหนึ่งหนึ่งไง"]),
         ("06", "S", "ข้าวเที่ยง", ["ข้าวเที่ยง", "ข้าว เที่ยง!"]),
         ("11", "B", "ถังใบนี้ บุกถล่มแมนยู 4-0 ถึงบ้าน!", ["ถังใบนี้ บุกถล่มแมนยู สี่ศูนย์ ถึงบ้าน!"])]


def seed_all(s):
    random.seed(s); np.random.seed(s); torch.manual_seed(s); torch.cuda.manual_seed_all(s)


def ff(a, f, sr):
    sf.write("/tmp/tc.wav", a, sr); subprocess.run([FF, "-y", "-v", "error", "-i", "/tmp/tc.wav", "-af", f, "-ar", str(R), "/tmp/td.wav"], check=True)
    return sf.read("/tmp/td.wav", dtype="float32")[0]


def median_f0(a, sr):
    f0, v, _ = librosa.pyin(a, fmin=50, fmax=900, sr=sr, frame_length=2048)
    f = f0[v & np.isfinite(f0)]
    return float(np.median(f)) if len(f) > 10 else None


def effect(a, sr, who, ver):
    m0 = median_f0(a, sr)
    if m0 is None: return None, None, None
    ratio = float(np.clip(TARGET[ver][who] / m0, 0.35, 2.6))
    fm = "preserved" if who == "F" else "shifted"
    t = TEMPO[ver][who]
    a = ff(a, f"rubberband=pitch={ratio:.4f}:formant={fm}" + (f",rubberband=tempo={t}" if t != 1 else ""), sr)
    if who == "S": a = ff(a, "highpass=f=200,equalizer=f=1400:t=q:w=1.2:g=5" if ver == "C" else "highpass=f=260,equalizer=f=2600:t=q:w=1:g=5", R)
    if who == "B":
        x = np.arange(len(a)) / R; a = a / (np.abs(a).max() + 1e-9)
        drive = 3.2 if ver == "C" else 2.0
        a = np.tanh(drive * a * (1 + .3 * np.sign(np.sin(2 * np.pi * 61 * x)))).astype("float32")
        a = ff(a, "highpass=f=150,equalizer=f=2000:t=q:w=1:g=4,lowpass=f=6500" if ver == "C" else "highpass=f=220,equalizer=f=3000:t=q:w=1:g=5,lowpass=f=7500", R)
    if who == "F":
        a = ff(a, "bass=g=5:f=120,acompressor=threshold=0.1:ratio=3,aecho=0.8:0.6:60:0.25" if ver == "C" else "bass=g=6:f=90,lowpass=f=5000,acompressor=threshold=0.1:ratio=3", R)
    q = a[np.abs(a) > .02]
    if len(q) < R // 10 or not np.isfinite(a).all(): return None, None, None
    a = (a / np.sqrt((q ** 2).mean()) * .13).astype("float32")
    return a, round(m0, 1), median_f0(a, R)


from voxcpm import VoxCPM
model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False); sr = model.tts_model.sample_rate
raw = []
for ver in ("C", "D"):
    for lid, who, text, says in LINES:
        sl = says[ver] if isinstance(says, dict) else says
        for si, say in enumerate(sl):
            for s in SEEDS[ver]:
                seed_all(s)
                wav = model.generate(text=DESC[ver][who] + say, cfg_value=2.0, inference_timesteps=10)
                y, _ = librosa.effects.trim(np.asarray(wav, dtype=np.float32), top_db=35)
                if len(y) / sr > 8: continue
                f = f"{OUT}/raw/{ver}_{who}_line{lid}_v{si}_seed{s}.wav"; sf.write(f, y, sr)
                raw.append(dict(ver=ver, line=lid, who=who, text=text, say=say, seed=s, variant=si, raw=f))
del model; gc.collect(); torch.cuda.empty_cache()
from transformers import pipeline
asr = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo", dtype=torch.float16, device="cuda")
norm = lambda t: re.sub(r"[\s!?.,\-]", "", t.replace("หนึ่งหนึ่ง", "11").replace("1-1", "11").replace("1 1", "11").replace("สี่ศูนย์", "40").replace("4-0", "40").replace("4 0", "40").replace("เบรนฟอร์ด", "เบรนท์ฟอร์ด").replace("งงงงง", ""))
runs = []
for r in raw:
    y, _ = sf.read(r["raw"], dtype="float32")
    a, m0, m1 = effect(y, sr, r["who"], r["ver"])
    if a is None: continue
    f = f"{OUT}/{r['ver']}_{r['who']}_line{r['line']}_v{r['variant']}_seed{r['seed']}.wav"; sf.write(f, a, R)
    z = np.concatenate([np.zeros(4000, np.float32), librosa.resample(a, orig_sr=R, target_sr=16000), np.zeros(4000, np.float32)])
    heard = asr({"raw": z, "sampling_rate": 16000}, generate_kwargs={"language": "th", "task": "transcribe"})["text"].strip()
    sim = round(difflib.SequenceMatcher(None, norm(r["text"]), norm(heard)).ratio(), 3)
    bee = ("ผึ้ง" in heard) if r["line"] == "01" else None
    runs.append(dict(r, file=f, heard=heard, similarity=sim, bee_heard=bee, seconds=round(len(a) / R, 2), f0_raw=m0, f0_out=None if m1 is None else round(m1, 1)))
    print("TAKE", r["ver"], r["line"], r["who"], "v%d" % r["variant"], r["seed"], runs[-1]["seconds"], "f0", m0, "->", runs[-1]["f0_out"], sim, "|", heard, flush=True)
json.dump(runs, open(OUT + "/takes.json", "w"), indent=1, ensure_ascii=False)
best = {}
for x in runs:
    k = (x["ver"], x["line"]); score = x["similarity"] + (0.3 if x["bee_heard"] else 0)
    if k not in best or score > best[k][0]: best[k] = (score, x)
json.dump({f"{k[0]}_{k[1]}": v[1] for k, v in best.items()}, open(OUT + "/best.json", "w"), indent=1, ensure_ascii=False)
for k, (sc, v) in sorted(best.items()): print("BEST", k, v["file"].split("/")[-1], v["similarity"], v["f0_out"], "|", v["heard"], flush=True)
