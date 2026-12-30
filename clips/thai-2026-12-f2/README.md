# Thai film parts (TREASURE THAI)

Shots, music and voice made on the laptop with free tools. Nothing here is posted.

## Voice

VoxCPM2 (Apache 2.0), one invented Thai storyteller (adult man about 45, calm, warm, deep), designed from words only, never a real person; reference = own design take seed 27. Five takes a line, best by Whisper read-back, leading and trailing silence trimmed, speed-up at most 12%. Line text and the full read-back are in the private order folder.

| line | seed | length / max | note | read-back score |
|---|---|---|---|---|
| 01 | 22 | 3.24 / 3.4 s | fits LISTEN FIRST: low read-back | 0.61 |
| 02 | 11 | 3.64 / 3.8 s | fits | 0.82 |
| 03 | 33 | 2.2 / 2.2 s | fits LISTEN FIRST: low read-back | 0.78 |
| 04 | 55 | 1.42 / 1.6 s | fits | 1.00 |
| 05 | 55 | 4.2 / 4.2 s | fits LISTEN FIRST: low read-back | 0.76 |
| 06 | 22 | 3.93 / 2.8 s | TOO LONG at a natural pace: needs 3.93 s (kept untrimmed, not sped up past 12%) | 0.97 |
| 07 | 11 | 8.0 / 5.8 s | TOO LONG at a natural pace: needs 8.0 s (kept untrimmed, not sped up past 12%) | 0.85 |
| 08 | 22 | 3.6 / 3.6 s | fits LISTEN FIRST: low read-back | 0.78 |
| 09 | 22 | 1.97 / 2.4 s | fits LISTEN FIRST: low read-back | 0.75 |

## Music

ACE-Step 1.5 (MIT; turbo 2B + 0.6B LM, 8 steps), 34 s, instrumental, 3 seeds (101, 202, 303), WAV + MP3 192k. Prompt: "Instrumental, no vocals. quiet mystery, plucked hammered dulcimer, soft bamboo flute far away, warm low drone, light wooden clicks, slowly opens up from 10 seconds"

Honest note: Opens gently; seed 202 has a short dip at 5.4 s. All three seeds fade out and end by themselves.

### Voice retakes (#1760), same file names, replace the earlier files

Five new takes each, same voice and reference; the file was replaced only when the new take read back better.

| line | seed | length / max | note | read-back score |
|---|---|---|---|---|
| 01 | 88 | 3.4 / 3.4 s | fits | 0.72 |
| 05 | 88 | 4.2 / 4.2 s | fits | 0.81 |
| 08 | 99 | 3.6 / 3.6 s | fits | 0.91 |
| 09 | 77 | 2.24 / 2.4 s | fits | 0.93 |

## Shots (UPGRADED: SDXL still -> Wan 2.2 TI2V-5B picture-first, 49 frames -> RIFE x2 + RealESRGAN x2, 1080x1920; _hd = 48 fps, _hd_slow = 24 fps slow motion)

| shot | still seed | video seed | file | note |
|---|---|---|---|---|
| 2A | 11 | 4242 | video/hd/5b_th_2A_round_ditch_ring_above_704x1280_49f_seed4242_i2v_hd.mp4 | a round ring of trees and dark water with an earth bank inside, in bright rice fields, seen from high at an angle (not straight down); only a slight drift, add a slow rise in the edit; no houses |
| 2B | 22 | 4242 | video/hd/5b_th_2B_lotus_ditch_glide_704x1280_49f_seed4242_i2v_hd.mp4 | still ditch with lotus leaves and one pink flower, mossy bank, tall trees in misty first light, mirror reflections; beautiful but nearly static (no glide), add a slow push in the edit |
| 2C | 33 | 4242 | video/hd/5b_th_2C_elephant_caravan_teak_704x1280_49f_seed4242_i2v_hd.mp4 | an elephant and a younger one with baskets walk away down a forest path in light beams and mist, real walking motion; one tiny figure far away, only from behind |
| 2D | 55 (retry) | 4242 | video/hd/5b_th_2D_bricks_in_roots_704x1280_49f_seed4242_i2v_hd.mp4 | WEAK: an old mossy brick wall and brick floor in a bare forest, low angle; nearly static, no tree roots, and it looks more like a European wall than an old Thai earth bank. The first stills had roots but no bricks. Use briefly or replace with an old picture |

### Voice retakes (#1765), same file names, replace the earlier files

| line | seed | length / max | note | read-back score |
|---|---|---|---|---|
| 01 | 131 | 4.42 / 3.4 s | the FALLBACK text from #1765 (the road name was still misheard when spelled) | 0.93 |
| 08 | 121 | 4.36 / 3.6 s | help spelling from #1765 | 0.92 |

## Finished film (#1803)

`final/f2.mp4` 38.4 s, 1080x1920, 30 fps, -14 LUFS (true peak -1.3 dB); `final/f2-cover.jpg` (ring ditch, กว่าหนึ่งพันสองร้อยแห่ง); `final/f2-small.mp4` 720x1280, 2.53 MB. Voice lines 1-9 in order, music M2 seed 202 (strongest opening, looped with a crossfade). Thai key words exactly as in #1751, font Kanit (SIL OFL). Bottom line: ภาพจำลองจาก AI on made shots, Holt S. Hallett, 1890 on the old pictures (two route maps and the ruins engraving with lines 7 and 8). Last line holds 1.5 s.

Honest: only one aerial shot exists (2A), so it returns several times (twice mirrored and pushed in on 'not only one' and '1,200 sites'); 2D (brick wall) shows for about 1.3 s on 'keep out enemies'; the wall plan old_f was left out (big English words on it); the maps still show small printed place names. Whisper read-back (Thai): all nine lines in order, but line 1 'ถนนพหลโยธิน' is not recognised and line 2 (พะเยา, เนินวัด) and line 7 (ไม้ไผ่) are misheard: worth a Thai ear before posting.

## Voice retakes (#1845), 27 Dec 2026

Lines 1 and 2 replaced; line 7 kept (no new take was heard better, and in the new film it is heard right, ไม้ไผ่ included). Line 1 is back to the written ถนนพหลโยธิน (an earlier round had put in 'ถนนใหญ่ที่เราขับผ่านทุกวัน', which did not match the caption). Film re-made under the same names: `final/f2.mp4` now 42.4 s, -14 LUFS, small 2.78 MB. Line 2 is spoken more slowly, word by word.

## Version 3, new sound (#2164, #2166), 30 Dec 2026

- **Voice:** the native Thai storyteller (vidIQ library voice "Songkran"), from the treasure chat's links. Lines 1, 2, 3, 4, 5, 7, 8 and 9; line 6 is left out (#2166). Originals: `voice-v3/raw_lineNN.mp3`. Used files: `voice-v3/lineNN.wav`, silence trimmed at both ends, each line brought to the same loudness (-17.3 to -18.0 LUFS, within 0.7 dB), never sped up, 0.30 s between lines.
- **Music:** the quiet Singapore Stone track `music/sg_quiet_80s_seed202.wav`, no loop, soft 2.5 s fade at the end, no hits, no gong, no thud.
- **Loudness, measured:** in the mix, voice -18.4 LUFS; music while he speaks -37.7 LUFS (**19.3 dB under the voice**); music over the whole film -35.1 LUFS (16.7 dB under, the gaps between lines included). Finished film -14.0 LUFS, peak -1.7 dBFS (so in the finished file, voice about -14 and music under speech about -33).
- **Pictures:** the same shots and Thai words, cut to the new times; the two shots and the words of line 6 are gone; ถนนพหลโยธิน stands whole on frame 0.
- `final/f2-v3.mp4`: 40.27 s, 1080x1920. `final/f2-v3-1280.mp4`: 720x1280, 2.67 MB. The treasure chat's own cover stays.
- **Whisper read-back of the finished mix (Thai):** all eight lines in order. Heard: "ถนนประหลโยทินที่เราขับผ่าน ตัดทะลุคู่เมืองโบราณที่พยาวเมืองรูปไข่ยาว 850 เมตรล้อมอยู่รอบเนินวัดคู่ 2 ชั้น คันดิน 3 ชั้นและไม่ได้มีแค่ที่เดียวภาพถ่ายจากเครื่องบินเผยชุมชนโบราณกว่า 1200 แห่งทั่วไทยปี 2427 เจ้าเมืองคนหนึ่งใช้ไม้ไภกับไม้ขีดไฟทำแผนที่เมืองร้างให้นักเดินทางเช้าอังกริปดูคู่พวกนี้ขุดไว้ทำไมกันสัตรู เก็บน้ำหรือบอกเขตเมืองแถวบ้านคุณมีคู่แปลกแปลกแบบนี้ไหม". The road name now comes back as a road name (the old voice was not recognised there); พะเยา, ไผ่, อังกฤษ, ศัตรู come back as near-spellings (Whisper's spelling, worth a Thai ear).
- **Honest:** 40.3 s, a little over the graders' 30 to 38 s: that is the new voice's natural pace with line 6 already out; nothing was sped up.
