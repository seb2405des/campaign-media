# Round 2: fixes + official Wan model + first full free clip (25 Dec 2026)

**Test only. Nothing posted. No social account touched.** Same laptop (RTX 4070 8 GB, WSL, lab idle, rented card off).
Round 1 is in the folder above (`../README.md`). Audio notes come from measurements and a speech recogniser, not from
listening. Seb has to listen.

## The full test clip

**`clip/free_tools_test_clip_v1.mp4`**: 10 s, 1080×1920, 24 fps, -14.6 LUFS. Every part was made with free tools on the laptop:

| Part | Tool (licence) | What |
|---|---|---|
| Shots | Wan 2.2 TI2V-5B, official (Apache 2.0) | city square 0–2 s, phone on sofa 2–4 s, second phone shot 4–6 s |
| Voice | VoxCPM2 (Apache 2.0) | invented warm young woman, take A seed 55, starts at 2.25 s |
| Music | ACE-Step 1.5 (MIT) | seed 404, first 10 s, its hit at 2 s lands on the first cut; turned down under the voice, faded at the end |
| Text | ffmpeg + Windows fonts (Leelawadee UI, Segoe UI) | "6 ศึกชิงแชมป์โลก", end card "ชกวันไหน ดูช่องไหน" + "eventglobe.app", "AI-generated" label |
| Assembly | ffmpeg | `clip/build_clip.sh` |

Check: Whisper read the **finished clip's** soundtrack back as "หกศึกชิงแชมโลก ชกวันไหนดูช่องไหนดูได้ที่ eventglobe.app":
the whole line, words correct, audible over the music.
Not done: no upscaler (704×1280 scaled to 1080×1920 with lanczos); a Thai speaker has not checked the voice or the text.

## Step 2a: music, end fixed

Same prompt as round 1, `duration=30`, seeds 404, 505, 606, 707 (31–39 s each, 7.9 GB peak, load 55 s).
Each was cut to about 20 s at the quietest point between 18.5 and 20.5 s, then faded over 1.5 s (`music/cuts.json`).

| File | Note (from level curve + spectrogram) |
|---|---|
| `music/ace-step_natural_end_seed404.wav` | **Best so far.** Quiet opening, a hit right at 2 s, beat from 4.5 s, then it winds down and **ends by itself** at about 24.5 s. The first track that follows the prompt's opening. |
| `music/ace-step_20s_fade_seed404.wav` | The same track, cut at 19.45 s with a fade. |
| `music/ace-step_20s_fade_seed505.wav` | Slow steady build, no hit at 2 s. |
| `music/ace-step_20s_fade_seed606.wav` | Pulsing intro, builds to full at about 9.5 s. |
| `music/ace-step_20s_fade_seed707.wav` | Same busy beat all the way through. |

Lesson: ask for 30 s and cut, and make 4+ seeds. About 1 in 4–7 follows the timing in the prompt.

## Step 2b: Thai voice, takes + automatic pick

30 takes: 3 invented voices × 5 seeds (11, 22, 33, 44, 55) × 2 versions of the line. Whisper large-v3-turbo read each one
back. Score = how close the Thai is, + "six" heard as หก, + web address heard, − takes over 6.5 s. All in `voice/takes_scored.json`,
all clips in `voice/all_takes/`.

- A: `หก ศึกชิงแชมป์โลก ชกวันไหน ดูช่องไหน ดูได้ที่ eventglobe.app`
- B: same, address spelled in Thai: `... ดูได้ที่ อีเว้นท์โกลบ ดอท แอพ`

Results: **B did not help.** It was worse, so keep the address as written. About 1 take in 5 is word-perfect and 2 in 5
are usable. The scoring caught the bad takes (babble, 9 s takes, missing words). Some "errors" are spelling only:
ศึก and สึก sound the same. But หก is often heard as พก.

Picked (`listen/`): woman A seed 55 (perfect), presenter A seed 55 (address heard as "eventglobedare.app"),
man A seed 11 (address right, "six" heard as พก).

## Step 2c + 3: video

Official model: **Wan 2.2 TI2V-5B** (Wan-AI, Apache 2.0), ComfyUI copy by Comfy-Org (`Comfy-Org/Wan-2.2`, Apache 2.0):
model 10 GB + text encoder umt5-xxl fp8 6.7 GB + VAE 1.4 GB. 30 steps, CFG 5, uni_pc / simple, shift 8, 24 fps, ComfyUI `--lowvram`.
Same prompts as round 1, plus "extra hands" in the negative prompt.

| File | Model | Size, length | Time | GPU peak | How it looks |
|---|---|---|---|---|---|
| `video/5b_shot1_phone_sofa_704x1280_49f_seed4242.mp4` | 5B | 704×1280, 2 s | 9.9 min | 7.9 GB | **Good.** Dark, cinematic, TV soft and out of focus, two believable adult hands, no face, no logo |
| `video/5b_shot1_phone_sofa_704x1280_49f_seed1111.mp4` | 5B | 704×1280, 2 s | 8.9 min | 7.9 GB | **Good.** Silhouette of hands and phone, soft TV behind |
| `video/5b_shot2_city_square_704x1280_49f_seed4242.mp4` | 5B | 704×1280, 2 s | 9.3 min | 7.9 GB | **Good.** Empty square, wet tiles, glowing screen; the screen is sharp, not out of focus |
| `video/5b_shot1_phone_sofa_704x1280_121f_seed4242.mp4` | 5B | 704×1280, 5 s | 29.4 min | 7.9 GB | It fits, but it is slow (16 min to generate + 13 min to decode) and softer, blurrier, less polished than the 2 s shots. Not worth it on 8 GB: use 2 s shots and cut between them. Untested fix: tiled decoding |
| `video/aio_shot1_phone_sofa_480x832_33f_seed1111.mp4` | AIO v10 | 480×832, 2 s | 1.6 min | 6.7 GB | Not usable: third hand again |
| `video/aio_shot1_phone_sofa_480x832_33f_seed2222.mp4` | AIO v10 | 480×832, 2 s | 1.8 min | 7.3 GB | Clean: two hands, bright cosy room, TV off |
| `video/aio_shot2_city_square_480x832_33f_seed1111.mp4` | AIO v10 | 480×832, 2 s | 1.9 min | 7.0 GB | Clean: empty street, glowing screen, no lettering |
| `video/aio_shot2_city_square_480x832_33f_seed2222.mp4` | AIO v10 | 480×832, 2 s | 1.7 min | 7.3 GB | Clean: empty square, glowing screen |
| `video/aio_shot1_phone_sofa_480x480_81f_seed4242.mp4` | AIO v10 | 480×480, 5 s | 2.3 min | 6.7 GB | 5 s works and is fast, but a third hand sits on the left the whole time |

WSL memory stayed inside the lab's 10 GB cap (peak about 8.5 GB RAM + 2.8 GB swap). No settings were changed.

Verdict: the **official 5B model is the one to use**. It has a clean licence, an official publisher, renders at upright
phone size directly, and both seeds were usable. The cost is about 10 minutes per 2-second shot. The AllInOne is 5× faster
but keeps adding a third hand, and its author has abandoned it.
Not tested: Real-ESRGAN upscaling (downloaded, BSD-3, licence saved; the 5B already renders at 704×1280).

## Licences read today (in `../licences/`)

Wan 2.2 TI2V-5B card (Apache 2.0, "we claim no rights over your generated contents"), Comfy-Org Wan-2.2 repo info
(Apache 2.0), Real-ESRGAN (BSD-3). Earlier: ACE-Step (MIT), VoxCPM2 (Apache 2.0), Wan 2.2 GitHub (Apache 2.0),
ComfyUI (GPL-3.0, the program only).

## Scripts (`scripts/`)

`step2_acestep_long.py` (music), `step2_score_takes.py` (Whisper pick), `step23_video.py` + `step23_run_queue.sh` (ComfyUI
jobs with memory logging), `../round2/clip/build_clip.sh` (assembly). `step2_voxcpm_takes_AS_RUN.py` is the take
generator as it ran. Its scoring part broke (quote marks lost on the way into WSL) and was replaced by `step2_score_takes.py`.
