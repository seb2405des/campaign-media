# Clip A "First Saturday of the year: which channel" (Thai, @bangkok.101): parts (request: shared memory note #1848)

Made on the laptop (RTX 4070 8 GB) with the free pipeline (VoxCPM2, ACE-Step 1.5, SDXL stills + Wan 2.2 TI2V-5B Turbo). **Nothing was posted.** Agent 1 assembles the clip.
Status: all parts ready, see the end of this file.

## Shots: Wan 2.2 TI2V-5B Turbo (Apache 2.0), `video/hd/`

Each shot: an SDXL still (4 seeds, best picked by eye) animated with Wan 2.2 TI2V-5B Turbo (4 steps, CFG 1), 121 frames = 5 s at 24 fps, then RealESRGAN x2 to 1080x1920. `_hd.mp4` is 24 fps; `_hd_slow.mp4` is the same take slowed. The order asks for 2 s: cut any 2 s you like.
Negative prompt: "text, letters, readable writing, logo, watermark, brand, face, child, distorted hands, extra fingers, extra hands, low quality".

| File | Prompt | Still seed | How it looks |
|---|---|---|---|
| A2 `video/hd/5bt_bkA2_friends_cheer_tv_..._hd.mp4` | Seen from behind, two adult friends on a sofa raising their arms in joy toward a television that shows only a soft green blur, dark living room at night (+ realism and safety words) | 22 | Good, all 5 s: two friends from behind, arms up, green TV, steady |
| A3 `video/hd/5bt_bkA3_phone_lights_icedtea_..._cut_hd.mp4` | A smartphone lying face up on a wooden table lights up with a plain glowing shape and no text, a glass of Thai iced tea with ice beside it, warm evening light, no people (+ realism words) | 33 | Fair: phone and iced tea on a wooden table, warm light; the phone stays dark (it does not light up). Cut to 46 frames (1.9 s; the slow file is longer): after that a spoon-like object comes in from the right |
| A4 `video/hd/5bt_bkA4_window_fireworks_phone_..._cut_hd.mp4` | A dark window at night with soft out-of-focus fireworks far away over a city, the dark silhouette of an adult hand holding a smartphone in front of the window (+ realism and safety words) | 11 | Good: a hand holds a phone at a big window, fireworks bloom over the city lights; the phone shows a soft sky picture, nothing readable. Cut to 70 frames (2.9 s): later a blue blob appears at the bottom |
| A1 `video/hd/5bt_bkA1_hands_phone_streetfood_..._hd.mp4` | Adult hands holding a smartphone at a busy night street-food stall in Bangkok, warm string lights, plate of noodles on the table (+ realism and safety words; still remade twice, earlier phone screens showed a camera view with readable bits) | 111 | Good, all 5 s: two hands frame a phone over a plate of noodles under warm lights; the screen shows the food, nothing readable; blurred people far behind, no faces |

## Voice: VoxCPM2 (Apache 2.0), `voice/`

An invented voice (no real person), the same presenter voice as the Sunday Thai clip: "An energetic young male sports presenter, excited confident announcer voice, Thai speaker", started from that clip's line L6. Five takes per line (seeds 11, 22, 33, 44, 55); the take that fits the order's length and reads back best with Whisper large-v3-turbo is kept. No take needed speeding up. L1 and L4 to L6 are heard as written. L2 and L3 carry English club names: Whisper writes them its own way (แม้นอยู่ = แมนยู, ไบร้ตัน = ไบรท์ตัน, ลิเวอร์ฟู = ลิเวอร์พูล, โคเวนที่ = โคเวนทรี); listened to by score only, they are sound-alikes, not other words. L5 โมโนแมกซ์ is heard as โอโนแม็กซ์: if that matters, say so and I re-take it.

| File | Line | Seed | Length | Whisper heard | Similarity |
|---|---|---|---|---|---|
| `voice/L1.wav` | เสาร์แรกของปี ดูบอลช่องไหน | 44 | 2.31 s (max 2.5) | เสาแรกของปี ดูบนช่องไหน | 0.89 |
| `voice/L2.wav` | แมนยู บุกเยือน ไบรท์ตัน หนึ่งทุ่มครึ่ง | 22 | 3.24 s (max 3.5) | แม้นอยู่ บุกเยือน ไบร้ตัน 1 ทุ่มครึ่ง | 0.82 |
| `voice/L3.wav` | ลิเวอร์พูล เปิดบ้านรับ โคเวนทรี สี่ทุ่มตรง | 55 | 3.38 s (max 3.5) | ลิเวอร์ฟู เปิดบ้านรับ โคเวนที่ 4 ทุ่มตรง | 0.91 |
| `voice/L4.wav` | อาร์เซนอล เปิดบ้านรับ อิปสวิช สี่ทุ่มตรง | 55 | 3.10 s (max 3.5) | อาเซนอ์ เปิดบ้านรับ อิปสวิช สี่ทุ่มตรง | 0.94 |
| `voice/L5.wav` | ทุกนัด ถ่ายทอดทางโมโนแมกซ์ | 11 | 2.08 s (max 2.5) | ทุกนัดถ่ายท่อทางโอโนแม็กซ์ | 0.90 |
| `voice/L6.wav` | ดูเวลาและช่องของทุกนัดได้ฟรี ที่ eventglobe.app ลิงก์อยู่ในโปรไฟล์ | 33 | 4.93 s (max 5.0) | ดูเวลาและช่องของทุกนัดได้ฟรีที่ Eventglobe.app ลิ้งค์อยู่ในโปรไฟล์ | 0.98 |

## Music: ACE-Step 1.5 (Apache 2.0), `music/`

30 s instrumental, 4 seeds made (101, 202, 303, 404). **Pick: `A_music_30s_seed202.wav`** (even level all through, about -15 LUFS). Spare: seed 101. Seed 404 left out (near-silent or too quiet). Lay it under the voice at about -14 dB.

Status: **all parts ready** (4 shots, 6 voice lines, music).
