# Free open-source tools test, 25 Dec 2026

> **Round 2 (same day):** fixes, the official Wan 2.2 5B model and the first full free test clip are in `round2/README.md`.

**Test only. Nothing here has been posted. No social account was touched.**
Brief: shared memory note #1591 / `claude/CLI-BRIEF-TEST-FREE-VIDEO-TOOLS-2026-12-25.md`.

Machine: ROG Zephyrus G16 laptop, RTX 4070 Laptop GPU (8 GB), 32 GB RAM. Everything ran inside WSL Ubuntu 24.04,
because Smart App Control blocks PyTorch on Windows itself. The lab caps WSL at 10 GB RAM + 8 GB swap (unchanged).
The rented card was not used (it is hibernated). No lab run was active: GPU at 0 MiB, WSL stopped before the test.
Free disk before: 600 GB.

Memory figures are the **whole card's** peak, sampled once a second with `nvidia-smi` (`scripts/vram_watch.sh`).
Time is wall-clock per result, models already loaded unless stated otherwise.

I (Claude) cannot hear audio. The audio notes below come from measurements (level curves, spectrograms, and a speech
recogniser reading the Thai back), **not from listening**. Seb has to listen before anything is used.

## Summary

| Test | Works on this laptop? | Verdict |
|---|---|---|
| 1. Music, ACE-Step 1.5 | Yes, ~25 s per 20 s track, 7.9 GB peak (only just fits) | Usable sound; it does not follow the timing in the prompt (no hit at 2 s, abrupt stop) |
| 2. Thai voice, VoxCPM2 | Yes, ~5 s per line, 6.6 GB peak | Middle of the line is clear; the leading "6" and "eventglobe.app" are not reliable; needs several takes |
| 3. Filmed shots, Wan 2.2 AIO | Yes, 64–70 s square, ~110 s upright, 7.1 GB peak | Square shots look like real stock footage; upright shots went wrong (extra hand, fake letters, people) |

Listen first: `music/ace-step_seed202.wav`, `voice/extra_number_as_word/warm_young_woman.wav`.
Look first: `video/shot1_phone_sofa_480x480_seed4242.mp4`, `video/shot2_city_square_480x480_seed4242.mp4`.

---

## Test 1: music, ACE-Step 1.5

- **Tool and version:** ACE-Step 1.5 (package `ace-step` 1.5.0), repo commit `2e59c9d` (14 Dec 2026). Models: DiT `acestep-v15-turbo` (2B) + LM `acestep-5Hz-lm-0.6B`, PyTorch backend: the README's setting for 6–8 GB cards. 8 steps, guidance 1.0 (turbo).
- **Licence:** MIT (repo `LICENSE` and Hugging Face card both say MIT, copies in `licences/`).
- **How it was run:** the same package as `uv run acestep`, but called from Python (`scripts/test1_acestep.py`) so the seeds are exact. The `uv sync` install worked as the brief says. The 0.6B LM is not in the default download; the `acestep-download` script fetched it.
- **Exact prompt (caption):** "Instrumental, no vocals. Dark cinematic sports trailer, 100 BPM, minor key. Starts on one low sustained tension note, a single deep impact at 2 seconds, then a clean heavy beat with sub bass and tight drums. Confident, modern, minimal. Clear ending."
  Also passed: `instrumental=True`, lyrics `[Instrumental]`, `bpm=100`, `duration=20`.
- **Load time:** 52 s (models already downloaded).
- **Size on disk:** models 7.3 GB for this setting (turbo 4.5 + LM 0.6B 1.3 + text encoder 1.2 + VAE 0.3); the default download also brings the 1.7B LM (3.5 GB, not used). Python env 7.7 GB.

| File | Seed | Time | GPU memory peak | How it sounds (from measurements) |
|---|---|---|---|---|
| `music/ace-step_seed101.wav` | 101 | 32.1 s | 7.9 GB | Dense and loud from the first second, no quiet opening note, no clear hit at 2 s; music stops at 17.7 s, then 2 s of near-silence. |
| `music/ace-step_seed202.wav` | 202 | 24.2 s | 7.9 GB | Closest to the brief: a pulsing low intro, a clear lift at about 4.8 s, strong sub bass in the last 4 s; it is cut off at 19.3 s, not a proper ending. |
| `music/ace-step_seed303.wav` | 303 | 24.3 s | 7.9 GB | Busy all the way through, the drop also lands at about 4.8 s, not 2 s; cut off at 19.3 s. |

Spectrograms: `music/spec_seed*.png`. All three are 48 kHz stereo and peak at -1 to -2 dBFS.
Honest line: it makes real-sounding produced music fast and for free, but it treats timing words ("impact at 2 seconds",
"clear ending") as a mood, not as a plan. Expect to trim or fade the ending in ffmpeg.

## Test 2: Thai narrator, VoxCPM2

- **Tool and version:** `voxcpm` 2.0.3 (pip), model `openbmb/VoxCPM2` at revision `7936080`. PyTorch had to be pinned to 2.10 (the newest, 2.16, breaks `voxcpm` on import). Settings: `cfg_value=2.0`, `inference_timesteps=10`, seed 2512.
- **Licence:** Apache 2.0 (GitHub `LICENSE` and Hugging Face card, copies in `licences/`). Thai is on its list of 30 languages.
- **Voices:** made from a description in words only. No reference audio was given, so nothing was cloned. No real person's voice was used, and not Tonce's.
- **Fits in 8 GB?** Yes. Peak 6.6 GB for the whole card (PyTorch itself 5.4 GB). It runs at about real time.
- **Size on disk:** model 4.7 GB, Python env 3.2 GB. First load took 4.8 min, including the model download.
- **Check method:** Whisper large-v3-turbo (MIT, free) transcribed each clip back to Thai text.

Exact prompts: the voice description in brackets, then the line. Line as given:
`6 ศึกชิงแชมป์โลก ชกวันไหน ดูช่องไหน ดูได้ที่ eventglobe.app`

| File | Voice description in the prompt | Length | Time | What the recogniser heard / note |
|---|---|---|---|---|
| `voice/confident_young_man.wav` | (A confident young man, clear steady voice, Thai speaker) | 5.1 s | 5.8 s | "ประเทศ สึก ถึง แช้ม โลก ชก วัน ไหน ดู ช่อง ไหน ดู ได้ ที่ event grove.app": "6" lost, the rest close |
| `voice/warm_young_woman.wav` | (A warm young woman, friendly bright voice, Thai speaker) | 4.0 s | 4.3 s | "แล้วคิดควรเสกชิงแชมโลก ชกวันไหนดูช่องไหนดูได้ที่ eventglobe.app": "6" lost, URL clean |
| `voice/energetic_sports_presenter.wav` | (An energetic sports presenter, excited fast-paced announcer voice, Thai speaker) | 4.0 s | 4.4 s | "เขียบสิบชิงแชมโลกชักวันไหนดูช่องไหน ดูได้ที่ Event Global Act 4": "6" lost, URL garbled |

**Extra (not in the brief), same voices, number written as a word:** `หก ศึกชิงแชมป์โลก ชกวันไหน ดูช่องไหน ดูได้ที่ eventglobe.app`

| File | Length | What the recogniser heard / note |
|---|---|---|
| `voice/extra_number_as_word/warm_young_woman.wav` | 3.5 s | "6 สึกชิงชัมโลก ชกวันไหน ดูช่องไหน ดูได้ที่ eventglobe.app": **best clip of the test** |
| `voice/extra_number_as_word/energetic_sports_presenter.wav` | 4.6 s | "พวกสึกชิงแชมโลก ... ดูได้ที่ Event Globe แล้ว": "6" still lost |
| `voice/extra_number_as_word/confident_young_man.wav` | 10.1 s | Failed: about 5 s of babble before the line. Do not use. |

Honest line: the Thai is mostly understandable and it is very fast, but every take is a gamble. Write numbers as Thai
words, make 3–5 takes per line, and keep only the ones that read back correctly. A Thai speaker should check the tone
and accent; the recogniser cannot judge whether it sounds natural.

## Test 3: filmed-style shots, Wan 2.2 (Rapid AllInOne) in ComfyUI

- **Tool and version:** ComfyUI 0.50.0 (commit `f9d2c10`, 24 Dec 2026), started with `--lowvram`, PyTorch 2.11. Model file `v10/wan2.2-t2v-rapid-aio-v10.safetensors` (text-to-video, **no "nsfw" in the name**) from `Phr00t/WAN2.2-14B-Rapid-AllInOne`, revision `30e803b`.
- **Licence:** the model card says Apache 2.0, and Wan 2.2 itself is Apache 2.0. ComfyUI is GPL-3.0 (this covers the program, not the videos it makes). Copies in `licences/`. **Note:** the author writes on the card that these merges are **no longer maintained and deprecated**. The merge also mixes in speed-up models from other authors. Check their licences before we rely on it.
- **Settings (all shots):** 33 frames (about 2 s at 16 fps), 4 steps, CFG 1, `euler_ancestral`, scheduler `beta`, seed 4242, as the card advises for v10. Text-to-video, so no starting picture was needed. Graph: `scripts/test3_wan.py`.
- **Negative prompt:** "text, letters, readable writing, logo, watermark, brand, face, people, child, distorted hands, extra fingers, low quality". At CFG 1 it has almost no effect.
- **Size on disk:** model 20 GB (21.3 GB in decimal units), ComfyUI + env 8.3 GB.
- **Memory:** WSL RAM peaked at about 8.4 GB plus 2.3 GB of swap, inside the lab's 10 GB cap. Nothing was changed.

Shot 1 prompt: "Close-up of two adult hands holding a smartphone on a sofa in a dim living room in the evening, soft flickering light from a television off-screen lights the hands, the phone screen glows softly and is blurred and unreadable, no face visible, cozy, cinematic, shallow depth of field, realistic film look."

Shot 2 prompt: "An empty city square at night, wet paving stones reflecting lights, a large outdoor video screen glowing far away and out of focus, slow steady camera push forward, no people, cinematic, realistic film look, soft bokeh lights."

| File | Size | Time | GPU memory peak | How it looks |
|---|---|---|---|---|
| `video/shot1_phone_sofa_480x480_seed4242.mp4` | 480×480 | 70 s | 6.7 GB | **Good.** Over-the-shoulder adult hands with a phone, blank glowing screen, TV and warm lamp behind. No face, no logo. Looks like stock footage. Very little movement. |
| `video/shot2_city_square_480x480_seed4242.mp4` | 480×480 | 64 s | 7.1 GB | **Good.** Low shot over wet paving towards a big blank screen, slight push forward, nobody close. But the screen is sharp, not out of focus. |
| `video/shot1_phone_sofa_480x832_seed4242.mp4` | 480×832 upright | 110 s | 7.0 GB | **Not usable.** A third hand with a watch appears, and the TV shows a person's body (no face). |
| `video/shot2_city_square_480x832_seed4242.mp4` | 480×832 upright | 109 s | 6.6 GB | **Not usable as is.** Fake lettering under the screen, cars and small figures in the distance: not empty. |

Still frames: `video/*_contact.png` (first, middle and last frame).
Honest line: the square shots look surprisingly real for a free model on a laptop, and fast. Upright needs more seeds
or a different prompt. The clips are only 2 s at 480 px, so they need upscaling for a 1080×1920 clip.

---

## What is where

- `music/`, `voice/`, `video/`: results and run logs (`run_log.json`, `runs.jsonl`)
- `licences/`: licence files and model cards as downloaded on 25 Dec 2026
- `scripts/`: the exact scripts used

Everything installed is on the laptop in WSL: `/home/lab/free-tools-test` (57 GB: models, envs and outputs), kept
apart from the lab folders. Delete that folder to free the space; nothing else was changed.
