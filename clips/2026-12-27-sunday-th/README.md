# Sunday 27 Dec, Thai: parts for the "which channel" TikTok (request: shared memory note #1603)

Made on the laptop (RTX 4070 8 GB) with the free pipeline of `seb2405des/free-video-tools` (approved by Seb, note #1602).
**Nothing was posted.** Agent 1 assembles the clip. Status: voice ✅, music ✅, shots A–D ✅ (seed 4242); backup seeds ✅ (seed 1111). ALL DONE.
(this README is updated when all are in).

## Voice: VoxCPM2 (Apache 2.0), `voice/`

One invented voice for all lines, described in words only: "(An energetic young male sports presenter, excited confident
announcer voice, Thai speaker)". No reference audio, not Tonce, not a real person. cfg 2.0, 10 steps.
Lines 1, 2, 5 and 6: 5 takes each. Lines 3 and 4: 15 takes each (5 + 10 extra, because they were weak).
Best take kept by Whisper large-v3-turbo read-back (English spellings of names count as correct).

| File | Line | Seed | Length | Whisper read-back | Note |
|---|---|---|---|---|---|
| `voice/L1.wav` | คืนวันอาทิตย์นี้ ดูบอลช่องไหน | 55 | 2.56 s | คืนวันอาทิตย์นี้ ดูบอนช่องไหน | บอล said as "บอน", which is normal in casual Thai |
| `voice/L2.wav` | เชลซี บุกเยือน โคเวนทรี สามทุ่มตรง | 22 | 2.40 s | เชลซี่ บุกเยือน โคเวนทรี สาม ทุ่ม ตรง | Good |
| `voice/L3.wav` | แมนยู เปิดบ้านรับ ฟอเรสต์ ห้าทุ่มครึ่ง | 106 | 2.88 s | แมนยู เปิดบ้านรับ Forest 5 ทุ่มครึ่ง | Word-perfect (1 of 15 takes) |
| `voice/L4.wav` | อาร์เซนอล เยือน คริสตัล พาเลซ ตีสอง | 44 | 2.56 s | อาเซนา ยืน Crystal Palace ตี 2 | **Weakest line.** Picked by hand: the top-scoring take was heard as "ที่สอง" (the second) instead of "ตีสอง" (2 a.m.). This take keeps the time and Crystal Palace right; "เยือน" is blurred. A Thai listener should check it |
| `voice/L5.wav` | ทุกนัด ถ่ายทอดทางโมโนแมกซ์ | 22 | 2.08 s | ทุกนัดถ่ายทอดทาง Monomax | Good |
| `voice/L6.wav` | เพิ่มทุกนัดของทีมคุณลงปฏิทิน ในแตะเดียว ที่ eventglobe.app | 11 | 4.64 s | เพิ่มทุกนัดของทีมคุณลงปฏิทินในแตะเดียวที่ Eventglobe.app | Word-perfect |

- The six lines add up to **17.1 s of speech**, which leaves very little room for pauses in a 14–18 s clip.
- Levels differ (L2 is about 10 dB quieter). Use `voice/levelled/` (each about -16 LUFS, trimmed) for the edit.
- Thai wording notes (facts not changed): "ในแตะเดียว" reads slightly unusual; "แค่แตะเดียว" is more natural.
  "ตีสอง" after "คืนวันอาทิตย์" is correct Thai for 02:00 on Monday morning.
- `voice/all_six_lines_preview.mp3` plays all six in a row. Every take with its read-back is in `voice/takes_scored.json`; the files are in `voice/all_takes/`.

## Music: ACE-Step 1.5 (MIT), `music/`

Prompt (instrumental, no names): "Instrumental, no vocals. Dark cinematic sports trailer, 100 BPM, minor key. Starts on
one low sustained tension note, a single deep impact at 2 seconds, then a clean heavy beat with sub bass and tight drums.
Confident, modern, minimal. Clear ending." 30 s, 2B turbo + 0.6B LM, 8 steps, 30–41 s per track.

| File | Seed | Loudness | Note (from spectrogram, not listened) |
|---|---|---|---|
| `music/music_30s_seed404.wav` | 404 | -13.1 LUFS | Low held opening, the beat comes in with a hit at about 2.4 s, steady, clean end at about 29 s. **Best fit for a short clip** |
| `music/music_30s_seed808.wav` | 808 | -14.2 LUFS | Steady from the start, lifts at about 9.6 s |
| `music/music_30s_seed909.wav` | 909 | -15.8 LUFS | Long held tension opening (about 9 s) before the beat: too slow for 14–18 s |
| `music/music_30s_seed1010.wav` | 1010 | -16.8 LUFS | Busy from the first second, drop at about 9 s |
| `music/music_30s_seed404_FROM_APPROVED_CLIP.wav` | 404 | -14.0 LUFS | The exact track under the approved test clip |

**Note:** the same seed does **not** give the same track twice (seed 404 today is different from the one in the approved
clip), so keep the files; don't count on remaking them from the seed. MP3 copies sit next to each WAV.

## Shots: Wan 2.2 TI2V-5B (Apache 2.0), `video/`

704×1280, 49 frames (2 s at 24 fps), 30 steps, CFG 5, uni_pc / simple, shift 8, ComfyUI `--lowvram`, about 10 min each.
Two seeds per shot (4242, 1111). Negative prompt: "text, letters, readable writing, logo, watermark, brand, face, child,
distorted hands, extra fingers, extra hands, low quality".

Prompts:
- **A** `sunA_hands_phone_sofa`: "Close-up of two adult hands holding a smartphone on a sofa in a dark living room in the evening, soft blue light from a television off-screen falls on the hands, the phone screen is a plain soft glow with nothing readable, no face visible, cinematic, shallow depth of field, realistic film look."
- **B** `sunB_back_sofa_tv`: "Seen from behind, an adult sitting on a sofa in a dark living room facing a television, the television glows softly and is out of focus with only a soft green blur on the screen, silhouette of the back of the head and shoulders, no face visible, cinematic, realistic film look."
- **C** `sunC_thumb_tap`: "Extreme close-up of an adult thumb tapping a smartphone screen that shows only a plain soft glow with no text, dark room, soft light on the skin, shallow depth of field, cinematic, realistic film look."
- **D** `sunD_phone_table_snacks`: "A smartphone lying face up on a wooden coffee table next to a bowl of snacks, dark living room, soft television glow in the blurred background, the phone screen is dark, no people, cinematic, shallow depth of field, realistic film look."

| File | Time | How it looks |
|---|---|---|
| `video/5b_sunA_hands_phone_sofa_704x1280_49f_seed4242.mp4` | 8.7 min | Good: two adult hands, blue-glowing phone, blue TV blurred behind, no face, no logo |
| `video/5b_sunB_back_sofa_tv_704x1280_49f_seed4242.mp4` | 8.9 min | Good: silhouette of head and shoulders from behind, TV a soft green blur, very dark |
| `video/5b_sunC_thumb_tap_704x1280_49f_seed4242.mp4` | 9.5 min | Good: adult thumb moving over a plain white-glowing screen, dark room, nothing readable |
| `video/5b_sunD_phone_table_snacks_704x1280_49f_seed4242.mp4` | 8.1 min | Good: phone lying dark on a wooden table beside a bowl of snacks, TV a soft teal glow behind, no people |
| `video/5b_sunA_hands_phone_sofa_704x1280_49f_seed1111.mp4` | 8.7 min | Good backup for A: two adult hands, glowing phone, big blue TV blurred behind |
| `video/5b_sunB_back_sofa_tv_704x1280_49f_seed1111.mp4` | 8.0 min | Good backup for B: clearer silhouette of head and shoulders, green TV glow, a bit lighter than seed 4242 |
| `video/5b_sunC_thumb_tap_704x1280_49f_seed1111.mp4` | 8.0 min | Good backup for C: thumb over a brighter plain white screen, dark room |
| `video/5b_sunD_phone_table_snacks_704x1280_49f_seed1111.mp4` | 8.0 min | Good backup for D: closer phone and snack bowl, TV a colourful blur (nothing readable) |
