# Thai film parts (TREASURE THAI)

Shots, music and voice made on the laptop with free tools. Nothing here is posted.

## Voice

VoxCPM2 (Apache 2.0), one invented Thai storyteller (adult man about 45, calm, warm, deep), designed from words only, never a real person; reference = own design take seed 27. Five takes a line, best by Whisper read-back, leading and trailing silence trimmed, speed-up at most 12%. Line text and the full read-back are in the private order folder.

| line | seed | length / max | note | read-back score |
|---|---|---|---|---|
| 01 | 33 | 3.68 / 2.2 s | TOO LONG at a natural pace: needs 3.68 s (kept untrimmed, not sped up past 12%) | 1.00 |
| 02 | 55 | 6.18 / 4.8 s | TOO LONG at a natural pace: needs 6.18 s (kept untrimmed, not sped up past 12%) | 0.99 |
| 03 | 22 | 1.46 / 1.8 s | fits | 0.97 |
| 04 | 11 | 2.05 / 2.4 s | fits | 1.00 |
| 05 | 33 | 1.86 / 2.2 s | fits | 1.00 |
| 06 | 22 | 3.8 / 3.8 s | fits | 0.86 |
| 07 | 33 | 2.78 / 3.4 s | fits | 1.00 |
| 08 | 55 | 3.07 / 3.2 s | fits | 1.00 |
| 09 | 22 | 3.27 / 3.4 s | fits | 0.96 |

## Music

ACE-Step 1.5 (MIT; turbo 2B + 0.6B LM, 8 steps), 34 s, instrumental, 3 seeds (101, 202, 303), WAV + MP3 192k. Prompt: "Instrumental, no vocals. old film mood, soft ticking pulse, lonely bamboo flute, low strings, slightly tense, stops for one second at 18 seconds, then one soft gong"

Honest note: The 1 s stop at 18 s is NOT in any seed: cut it in at 18 s in the edit, then lay the gong hit there. All three seeds fade out and end by themselves.

## Shots (UPGRADED, Turbo: SDXL still -> Wan 2.2 TI2V-5B Turbo picture-first, 121 frames = 5 s at 24 fps -> RealESRGAN x2, 1080x1920; _hd and _hd_slow are the same 5 s take)

| shot | still seed | video seed | file | note |
|---|---|---|---|---|
| 3A | 22 | 4242 Turbo 5 s | video/hd/5bt_th_3A_bw_aerial_1950s_704x1280_121f_seed4242_i2v_hd.mp4 | GOOD: black-and-white 1950s-style aerial over flat rice fields and winding rivers and canals, a steady forward flight for 5 s; small white farm buildings appear late (fine, no writing) |
| 3B | 11 | 4242 Turbo 5 s | video/hd/5bt_th_3B_hands_part_wet_grass_704x1280_121f_seed4242_i2v_hd.mp4 | GOOD: close, two weathered adult hands part tall wet green grass in warm backlight, slow real motion; no face |
| 3C | 44 | 4242 Turbo 5 s | video/hd/5bt_th_3C_red_earth_road_cut_704x1280_121f_seed4242_i2v_hd.mp4 | from above: red earth tracks with tyre marks between lines of green bush, slow steady drift; reads as red earth roads cut through scrub, not as one deep road cutting |
| 3D | 33 | 4242 Turbo 5 s | video/hd/5bt_th_3D_valley_sea_of_mist_704x1280_121f_seed4242_i2v_hd.mp4 | GOOD: dawn over green mountains, a sea of mist flowing through the valley below, slow camera move, very real |

## Finished film (#1803)

`final/f3.mp4` 32.2 s, 1080x1920, 30 fps, -14 LUFS (true peak -1.2 dB); `final/f3-cover.jpg` (sea of mist, หายไปจากพื้นดิน); `final/f3-small.mp4` 720x1280, 2.13 MB. Voice lines 1-9 in order, music M3 seed 202 (strongest opening, looped with a crossfade); the music stops for 1 s at line 5 and one soft low gong follows (the stop the music prompt asked for, made in the edit). Thai key words exactly as in #1751, font Kanit (SIL OFL). Bottom line ภาพจำลองจาก AI throughout (no old pictures for this film). Last line holds 1.5 s.

Honest: only four shots exist, so each returns two to five times with different framing (some mirrored). Whisper read-back (Thai): all nine lines in order; small slips at line 5 (รัฐ) and line 6 (เหตุผล, หมู่บ้าน).

## Version 3, new sound (#2166), 30 Dec 2026

- **Voice:** the native Thai storyteller (vidIQ library voice "Songkran"), 8 lines; old line 7 (the satellite line) is out. Files in `voice-v3/` carry the OLD numbers (01-06, 08, 09); originals `raw_lineNN.mp3`. Each line trimmed and brought to the same loudness (-17.6 to -18.0 LUFS), never sped up, 0.30 s between lines.
- **Music:** the quiet Singapore Stone track `music/sg_quiet_80s_seed202.wav`, soft fade at the end; no hits, no gong.
- **Loudness, measured:** in the mix, voice -18.0 LUFS; music while he speaks -37.5 LUFS (**19.5 dB under**); music over the whole film -35.7 LUFS. Finished film -14.0 LUFS, peak -1.8 dBFS.
- **Pictures:** same shots, cut to the new times; the satellite shot and its words are gone; "เมืองทั้งเมือง" / "หายไปจากพื้นดิน" whole on frame 0.
- `final/f3-v3.mp4` 32.86 s, 1080x1920; `final/f3-v3-1280.mp4` 720x1280, 2.19 MB. The treasure chat's own cover stays.
- **Whisper read-back of the finished mix (Thai):** all eight lines in order, nearly word for word: "เมืองทั้งเมืองหายไปจากพื้นดินบนภาพถ่ายจากเครื่องบินมันอยู่ตรงนั้นรูปร่างค่อนข้างกลมมีร่องรอยคู่น้ำคันดินแต่พอนักสำรวจไปถึงไม่พบร่องรอยของชุมชนโบราณนี่คือคำที่เขียนไว้ในทะเบียนของรัฐเหตุผลคือมีการตัดถนนใหม่และหมู่บ้านแถวนั้นย้ายที่บ่อยมันถูกถนนทับไปแล้วหรือไม่เคยมีอยู่จริงที่ไหนสักแห่งในจังหวัดน่านคำตอบอาจยังอยู่ใต้ดิน" (only คู่น้ำ for คูน้ำ).
