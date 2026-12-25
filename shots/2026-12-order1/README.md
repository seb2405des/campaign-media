# CLI ORDER 1 (shared memory note #1606): Thai voice + film shots

Made on the laptop (RTX 4070 8 GB) with the free pipeline of `seb2405des/free-video-tools` (note #1602).
**Nothing was posted.** Status: voice ✅ · shots arriving one by one in `video/`, in the note's order of importance
(1, 3, 5, 7, then 2, 4, 6, 8; two seeds each). This README is updated when all are in.

## Part A: Thai voice, VoxCPM2 (Apache 2.0), `voice/`

Voice: the same invented warm young woman as the approved test clip. Description "(A warm young woman, friendly bright
voice, Thai speaker)", plus the approved take `A_url_as_written__warm_young_woman__seed55.wav` as the reference so every
line keeps one voice. That take is our own invented voice, not a real person, and not Tonce. cfg 2.0, 10 steps.
5 takes per line (seed 55 first), 15 extra takes for line 8. Silence trimmed at the start and end. Best take kept by
Whisper large-v3-turbo read-back.

| File | Line | Max | Length | Seed | Whisper read-back | Note |
|---|---|---|---|---|---|---|
| `voice/line01.wav` | บิ๊กแมตช์ ดูช่องไหน | 2.0 s | 1.80 s | 55 | บิกแมท ดูช่องไหน | Sounds right; Whisper only drops the tone mark in the spelling |
| `voice/line02.wav` | แล้วแต่ว่าคุณอยู่ประเทศไหน | 2.0 s | 1.88 s | 55 | แล้วแต่ว่าคุณอยู่ประเทศไหน | Word-perfect |
| `voice/line03.wav` | เลือกประเทศ | 1.1 s | 0.98 s | 55 | เลือกประเทศ | Word-perfect |
| `voice/line04.wav` | ไทย | 1.0 s | 0.63 s | 33 | ทัย | Same sound as ไทย (spelling only) |
| `voice/line05.wav` | อินเดีย | 1.0 s | 0.86 s | 11 | INDIA | Right word (Whisper writes it in English) |
| `voice/line06.wav` | อเมริกา | 1.0 s | 0.78 s | 22 | อเมริกา | Word-perfect |
| `voice/line07.wav` | ออสเตรเลีย | 1.0 s | 0.85 s | 11 | Australia | Right word (Whisper writes it in English) |
| `voice/line08.wav` | แมตช์เดียวกัน เวลาของคุณ ช่องของคุณ | 1.9 s | **2.35 s** | 76 | แมทเดียวกัน เวลาของคุณ ช่องของคุณ | **Too long for 1.9 s.** No take out of 20 fits naturally. Also use `voice/line08_fit_1.9s.wav` (the same take sped up 24% to 1.90 s) |
| `voice/line09.wav` | ดูได้ที่ eventglobe.app ฟรี | 2.3 s | 2.07 s | 22 | ดูได้ที่ Eventglobe.app ฟรี | Word-perfect |

Thai notes (facts not changed):
- **Line 8** has ten syllables in 1.9 s, faster than natural speech. Several first takes were heard as "แม่เดียวกัน" ("same mother"). Suggestion: give it **2.4 s**, or shorten it to "แมตช์เดียวกัน เวลาคุณ ช่องคุณ".
- **Line 9:** "ดูฟรีที่ eventglobe.app" sounds a little more natural than putting ฟรี at the end. Optional.
- Lines 4–7 are single country names. Whisper is unreliable on one-word clips (it switched script for อินเดีย / ออสเตรเลีย), so a Thai ear should check them quickly.
- Every take with its read-back: `voice/takes_scored.json` and `voice/takes_scored_line08_extra.json`; the files are in `voice/all_takes/`.

## Part B: film shots, Wan 2.2 TI2V-5B (Apache 2.0), `video/`

704×1280, 49 frames (2 s at 24 fps), 30 steps, CFG 5, uni_pc / simple, shift 8, ComfyUI `--lowvram`, about 9–10 min each,
seeds 4242 and 1111. Every prompt ends with: "No face, nobody recognisable, no logo, no brand, no readable text,
photorealistic, cinematic light, calm slow camera movement." Negative prompt: "text, letters, readable writing, logo,
watermark, brand, face, child, distorted hands, extra fingers, extra hands, low quality".

Shots and results are added below as they finish.

| File | Time | Honest line |
|---|---|---|
| `video/5b_o1_1_tennis_court_rain_dusk_704x1280_49f_seed4242.mp4` | 9.5 min | Good: empty wet green tennis court at dusk, net, palms and tall buildings behind, no people, no readable text |
| `video/5b_o1_1_tennis_court_rain_dusk_704x1280_49f_seed1111.mp4` | 8.9 min | Good: wet court under a heavy storm sky, palms, puddle reflections, no people |
| ~~seed 4242 of shot 3~~ (left out) | 8.7 min | **Not delivered:** an invented brand mark appeared on the bag and red airline-style lettering on the plane, against "no logo, no readable text". A replacement, seed 2468, is queued |
| `video/5b_o1_3_racket_bag_airport_sunrise_704x1280_49f_seed1111.mp4` | 8.9 min | Good: racket bag silhouette against an airport window at sunrise, plane blurred behind, nothing readable |
| `video/5b_o1_5_flaming_wok_street_kitchen_704x1280_49f_seed4242.mp4` | 8.5 min | Good: wok with big flames on a blue gas burner, dark kitchen; only a hand edge at the handle, no face |
| `video/5b_o1_5_flaming_wok_street_kitchen_704x1280_49f_seed1111.mp4` | 8.6 min | Good: flaming wok in an outdoor street kitchen at night, blurred wall behind; a forearm and hand on the handle, no face |
| `video/5b_o1_7_clinic_reception_morning_704x1280_49f_seed4242.mp4` | 8.4 min | Good: bright empty lobby, tall windows, plants, shiny floor; reads as a modern clinic or office, nothing readable |
| `video/5b_o1_7_clinic_reception_morning_704x1280_49f_seed1111.mp4` | 8.4 min | Good: clean empty corridor with sunlit windows and a city behind, calm and clinical, no people, no text |
| `video/5b_o1_2_tennis_ball_line_night_704x1280_49f_seed4242.mp4` | 8.3 min | Good: yellow ball resting on the white line of a blue hard court under night lights, net blurred behind, no text |
| `video/5b_o1_2_tennis_ball_line_night_704x1280_49f_seed1111.mp4` | 9.0 min | Good: ball on the baseline, net and floodlight glow behind, wider view than seed 4242, no text |
| ~~seed 4242 of shot 4~~ (left out) | 8.5 min | **Not delivered:** invented logo marks and small lettering on the bag, an emblem and brand-style stripe on the shoes. Replacement seed 2468 queued with a stricter prompt (solid matte black bag, no shoes) and a stronger negative prompt |
| `video/5b_o1_4_racket_bag_hotel_night_704x1280_49f_seed1111.mp4` | 8.5 min | Usable: no logos (plain white shoes, plain bag, only a zip pull). Honest catch: the bag is long and narrow with a grip on top, so it reads more like a bat cover than a racket bag; seed 2468 (plain black bag) is queued as an alternative |
| `video/5b_o1_6_elegant_dish_candlelight_704x1280_49f_seed4242.mp4` | 8.8 min | Good: small plated dish with greens, steam rising, one candle on a dark wooden table; elegant and calm, lots of dark space above (room for text) |
| `video/5b_o1_6_elegant_dish_candlelight_704x1280_49f_seed1111.mp4` | 8.9 min | OK: steam and candle look good, warm brown tones; the food is only a small pile of greens, so it looks less "elegant dish" than seed 4242 |
| `video/5b_o1_8_hands_phone_waiting_room_704x1280_49f_seed4242.mp4` | 8.1 min | Good: two adult hands holding a dark phone (screen edge-on, nothing readable), bright clean waiting area blurred behind, blue seats |
| `video/5b_o1_8_hands_phone_waiting_room_704x1280_49f_seed1111.mp4` | 8.6 min | Good: adult hand on a dark phone beside a metal armrest, soft beige waiting room blurred behind, nothing readable; calmer than seed 4242 |
| `video/5b_o1_3_racket_bag_airport_sunrise_704x1280_49f_seed2468.mp4` | 8.8 min | Good replacement for seed 4242: dark plain bag in silhouette on a seat, golden sunrise, planes far and blurred, no markings, no lettering |
| `video/5b_o1_4_racket_bag_hotel_night_704x1280_49f_seed2468.mp4` | 9.5 min | Clean (no logos, only a zip pull): plain matte black bag alone at a hotel window, city lights blurred. Honest catch: the shape reads closer to a guitar gig bag than a racket bag. Neither take of shot 4 nails "racket bag"; if it matters, use it short or with words on screen |
