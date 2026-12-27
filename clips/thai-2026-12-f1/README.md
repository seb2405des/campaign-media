# Thai film parts (TREASURE THAI)

Shots, music and voice made on the laptop with free tools. Nothing here is posted.

## Voice

VoxCPM2 (Apache 2.0), one invented Thai storyteller (adult man about 45, calm, warm, deep), designed from words only, never a real person; reference = own design take seed 27. Five takes a line, best by Whisper read-back, leading and trailing silence trimmed, speed-up at most 12%. Line text and the full read-back are in the private order folder.

| line | seed | length / max | note | read-back score |
|---|---|---|---|---|
| 01 | 22 | 4.0 / 4.0 s | fits LISTEN FIRST: low read-back | 0.74 |
| 02 | 22 | 2.6 / 2.6 s | fits | 0.86 |
| 03 | 22 | 3.8 / 3.8 s | fits | 0.83 |
| 04 | 22 | 4.46 / 3.8 s | TOO LONG at a natural pace: needs 4.46 s (kept untrimmed, not sped up past 12%) LISTEN FIRST: low read-back | 0.75 |
| 05 | 44 | 4.5 / 4.0 s | TOO LONG at a natural pace: needs 4.5 s (kept untrimmed, not sped up past 12%) LISTEN FIRST: low read-back | 0.77 |
| 06 | 11 | 6.19 / 4.0 s | TOO LONG at a natural pace: needs 6.19 s (kept untrimmed, not sped up past 12%) | 1.00 |
| 07 | 55 | 1.59 / 2.2 s | fits | 0.94 |
| 08 | 11 | 5.14 / 4.0 s | TOO LONG at a natural pace: needs 5.14 s (kept untrimmed, not sped up past 12%) | 0.91 |
| 09 | 44 | 2.58 / 2.8 s | fits | 0.98 |

## Music

ACE-Step 1.5 (MIT; turbo 2B + 0.6B LM, 8 steps), 34 s, instrumental, 3 seeds (101, 202, 303), WAV + MP3 192k. Prompt: "Instrumental, no vocals. deep slow drums like heavy steps, low bronze gongs, wooden xylophone, a rising warm string line, big and royal, one second of full silence at 14 seconds, then stronger"

Honest note: The 1 s silence at 14 s is NOT in any seed (the model does not follow timed cues): cut 1 s of silence in at 14 s in the edit. All three seeds fade out and end by themselves.

### Voice retakes (#1760), same file names, replace the earlier files

Five new takes each, same voice and reference; the file was replaced only when the new take read back better.

| line | seed | length / max | note | read-back score |
|---|---|---|---|---|
| 01 | 99 | 5.81 / 4.0 s | longer than asked (OK per #1760) | 0.99 |
| 05 | 99 | 4.5 / 4.0 s | longer than asked (OK per #1760) | 0.84 |

## Shots (UPGRADED: SDXL still -> Wan 2.2 TI2V-5B picture-first, 49 frames -> RIFE x2 + RealESRGAN x2, 1080x1920; _hd = 48 fps, _hd_slow = 24 fps slow motion)

| shot | still seed | video seed | file | note |
|---|---|---|---|---|
| 1B | 33 | 4242 | video/hd/5b_th_1B_wild_herd_golden_mist_704x1280_49f_seed4242_i2v_hd.mp4 | herd in golden mist, steady, no warping seen |
| 1A | 55 | 4242 | video/hd/5b_th_1A_log_yard_funnel_above_704x1280_49f_seed4242_i2v_hd.mp4 | two long rows of upright posts forming a funnel over a misty grass plain from above; clean, but the camera barely moves (add a slow push in the edit); no square yard visible |
| 1C | 77 | 4242 | video/hd/5b_th_1C_elephant_behind_logs_704x1280_49f_seed4242_i2v_hd.mp4 | very close wrinkled elephant head and trunk in warm forest light, a calm second elephant behind; small movement only. NOT as ordered: no upright posts in frame (the posts stills came out as a grey desert with a modern tower). Watch the right edge: extra tusk tips, crop slightly |
| 1D | 77 | 4242 | video/hd/5b_th_1D_elephant_foot_red_earth_704x1280_49f_seed4242_i2v_hd.mp4 | close-up of a wrinkled elephant foot resting in red earth, sharp skin detail; NOT as ordered: nearly static, the foot is already down and no dust rises (use as a short hold or add a slow push) |
| 1E | 11 | 4242 | video/hd/5b_th_1E_empty_log_square_dusk_704x1280_49f_seed4242_i2v_hd.mp4 | dusk, mist among old wooden posts with cross rails, one bird flies across and out of frame (it flies down and sideways, not up); clean |

## Finished film (#1803)

`final/f1.mp4` 40.7 s, 1080x1920, 30 fps, -14 LUFS (true peak -1.2 dB); `final/f1-cover.jpg`; `final/f1-small.mp4` 720x1280, 2.67 MB. Voice lines 1-9 in order (line 8 = the #1752 correction), music M1 seed 202 (strongest opening; looped with a crossfade to cover 40.7 s), 1 s of music cut at line 7 with a deep thud as the gate falls. Thai key words exactly as written in #1751/#1752, font Kanit (SIL OFL). Bottom line: ภาพจำลองจาก AI on made shots; maker and year on the old pictures (Thomson 1865 on line 4, Mouhot engraving 1864 on lines 5-6, Norbury 1908 on line 5, signature cropped out). Last line holds 1.5 s. Shot 1C (odd tusk near the ear) was left out.

Whisper read-back (large-v3-turbo, Thai): all nine lines in order; misheard words fall on the voice lines already marked LISTEN FIRST (line 2 เพนียด, end of line 3, line 5 บาทหลวง and ลพบุรี).

## Voice retakes (#1845), 27 Dec 2026

New takes with help spelling (3 per line). Lines 3 and 5 replaced; line 2 kept (no new take was heard better). Film re-made under the same names: `final/f1.mp4` now 42.4 s, -14 LUFS, small 2.78 MB. In-film read-back now hears บาทหลวงฝรั่งเศส (line 5) almost right; เพนียด (line 2) and ลพบุรี stay soft.
