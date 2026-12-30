# Thai film parts (TREASURE THAI)

Shots, music and voice made on the laptop with free tools. Nothing here is posted.

## Voice

VoxCPM2 (Apache 2.0), one invented Thai storyteller (adult man about 45, calm, warm, deep), designed from words only, never a real person; reference = own design take seed 27. Five takes a line, best by Whisper read-back, leading and trailing silence trimmed, speed-up at most 12%. Line text and the full read-back are in the private order folder.

| line | seed | length / max | note | read-back score |
|---|---|---|---|---|
| 01 | 22 | 2.84 / 2.4 s | TOO LONG at a natural pace: needs 2.84 s (kept untrimmed, not sped up past 12%) | 0.98 |
| 02 | 44 | 2.8 / 2.8 s | fits | 0.97 |
| 03 | 44 | 5.57 / 4.6 s | TOO LONG at a natural pace: needs 5.57 s (kept untrimmed, not sped up past 12%) | 0.98 |
| 04 | 44 | 2.65 / 2.8 s | fits | 0.94 |
| 05 | 33 | 4.0 / 4.0 s | fits | 0.88 |
| 06 | 33 | 4.86 / 3.8 s | TOO LONG at a natural pace: needs 4.86 s (kept untrimmed, not sped up past 12%) | 0.89 |
| 07 | 33 | 3.38 / 3.4 s | fits | 0.98 |
| 08 | 22 | 1.26 / 1.4 s | fits | 1.00 |

## Music

ACE-Step 1.5 (MIT; turbo 2B + 0.6B LM, 8 steps), 32 s, instrumental, 3 seeds (101, 202, 303), WAV + MP3 192k. Prompt: "Instrumental, no vocals. curious light electronic pulse with soft Thai style hammered dulcimer, warm bass, clean and modern, a small stop at 13 seconds, then a surprise lift"

Honest note: The small stop at 13 s is NOT in any seed: cut it in at 13 s in the edit. Seed 101's level jumps up at 13.4 s, which is the closest to the 'lift'. All three seeds fade out and end by themselves.

## Shots (UPGRADED, Turbo: SDXL still -> Wan 2.2 TI2V-5B Turbo picture-first, 121 frames = 5 s at 24 fps -> RealESRGAN x2, 1080x1920; _hd and _hd_slow are the same 5 s take)

| shot | still seed | video seed | file | note |
|---|---|---|---|---|
| 4A | 22 | 4242 Turbo 5 s | video/hd/5bt_th_4A_earth_bank_forest_704x1280_121f_seed4242_i2v_hd.mp4 | GOOD: from above in low evening sun, two old square earth banks overgrown with grass in a thin forest, long shadows show the shape; slow drift; nobody. Honest: two squares, not one |
| 4C | 33 | 4242 Turbo, CUT to 2.7 s (64 frames) | video/hd/5bt_th_4C_rain_basin_forest_704x1280_121f_seed4242_i2v_cut_hd.mp4 | a still forest pool with mossy stones, rings on the water, soft misty light; cut before a hand reaches in at 2.9 s. Honest: lush wet forest and a stream pool, not a dry forest or a man-made earth basin |
| 4B | 22 | 4242 Turbo 5 s | video/hd/5bt_th_4B_forest_light_scan_704x1280_121f_seed4242_i2v_hd.mp4 | dark forest from the air at dusk, one thin green light line glows through the trees and slowly shifts; no aircraft (a faint grey wisp near the horizon at about 1 s is cloud). WEAK vs the order: one line along a clearing, not lines sweeping over the tree tops like a scanner; add sweeping green lines over it in the edit if wanted |
| 4D | 11 | 4242 Turbo 5 s | video/hd/5bt_th_4D_stream_stony_path_704x1280_121f_seed4242_i2v_hd.mp4 | GOOD: low to the ground, rain water runs over a stony bed through a forest, slow forward move, water glints; nobody. Honest: green and wet forest, not dry |

## Finished film (#1803)

`final/f4.mp4` 31.1 s, 1080x1920, 30 fps, -14 LUFS (true peak -1.1 dB); `final/f4-cover.jpg` (square earth banks, สี่เหลี่ยม); `final/f4-small.mp4` 720x1280, 2.09 MB. Voice lines 1-8 in order, music M4 seed 303 (strongest opening, looped with a crossfade); short music drop and one thud on สี่เหลี่ยม (line 5). Thai key words exactly as in #1751, font Kanit (SIL OFL). Bottom line ภาพจำลองจาก AI throughout (no old pictures for this film). Last line holds 1.5 s.

Honest: only four shots exist, so the square banks (4A) return often; the laser shot (4B) is a single green line, not a real scanner, used on lines 2-4; 4C is the cut 2.7 s version. Whisper read-back (Thai): all eight lines in order, but line 4 (มองทะลุต้นไม้), line 6 (ขุดดู, ภูเขา) and the last line คุณคิดว่ายังไง are misheard: the weakest voice of the four, worth a Thai ear or a re-take of lines 4, 6 and 8 before posting.

## Voice retakes (#1845), 27 Dec 2026

Lines 4 and 6 replaced; line 8 kept (all new takes the same). Film re-made under the same names: `final/f4.mp4` now 34.0 s, -14 LUFS, small 2.28 MB. In-film read-back now hears lines 4 and 8 exactly; line 6 (ขุดดู, ภูเขา) is still soft.

## Version 3, new sound (#2166), 30 Dec 2026

- **Voice:** the native Thai storyteller (vidIQ library voice "Songkran"), the same 8 lines; files `voice-v3/line01-08.wav` (originals `raw_lineNN.mp3`), each trimmed and brought to the same loudness (-17.5 to -18.0 LUFS), never sped up, 0.30 s between lines.
- **Music:** the quiet Singapore Stone track `music/sg_quiet_80s_seed202.wav`, soft fade at the end; the hit on "สี่เหลี่ยม" is gone, no hits.
- **Loudness, measured:** in the mix, voice -18.2 LUFS; music while he speaks -37.7 LUFS (**19.5 dB under**); music over the whole film -35.4 LUFS. Finished film -14.0 LUFS, peak -1.5 dBFS.
- **Pictures:** same shots, cut to the new times; "คอกช้าง" / "หรืออ่างเก็บน้ำ?" whole on frame 0.
- `final/f4-v3.mp4` 36.41 s, 1080x1920; `final/f4-v3-1280.mp4` 720x1280, 2.45 MB. The treasure chat's own cover stays.
- **Whisper read-back of the finished mix (Thai):** all eight lines in order: "คนเคยเชื่อว่านี่คือครอกช้างโบราณแต่แสงเลเซอร์จากฟ้าเล่าอีกเรื่องหนึ่งปี 2565เลเซอร์สแกนเมืองโบราณอูทอง 55 ตรางกิโลเมตรมันมองถลุต้นไม้เห็นรูปร่างของดินข้างล่างผู้เชี่ยวชาญเคยบันทึกว่าครอกนี้กลมแต่เลเซอร์บอกว่าสี่เหลี่ยมส่วนนคอกอีกแห่งใกล้กัน พอคุดดูกลับเป็นที่เก็บน้ำจากผู้เขาแล้วตกลงมันคือคอกช้าง หรืออ่างเก็บน้ำของคนโบราณ คุณคิดว่ายังไง". Near-spellings (ครอก, อูทอง, ถลุ, คุด, ผู้เขา for คอก, อู่ทอง, ทะลุ, ขุด, ภูเขา): worth a Thai ear on "ภูเขา".
