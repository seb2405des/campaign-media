# Clip A "First Saturday of the year: which channel" (Thai, @bangkok.101): parts (request: shared memory note #1848)

Made on the laptop (RTX 4070 8 GB) with the free pipeline (VoxCPM2, ACE-Step 1.5, SDXL stills + Wan 2.2 TI2V-5B Turbo). **Nothing was posted.** Agent 1 assembles the clip.
Status: shots arriving one by one; voice and music follow (this README is updated).

## Shots: Wan 2.2 TI2V-5B Turbo (Apache 2.0), `video/hd/`

Each shot: an SDXL still (4 seeds, best picked by eye) animated with Wan 2.2 TI2V-5B Turbo (4 steps, CFG 1), 121 frames = 5 s at 24 fps, then RealESRGAN x2 to 1080x1920. `_hd.mp4` is 24 fps; `_hd_slow.mp4` is the same take slowed. The order asks for 2 s: cut any 2 s you like.
Negative prompt: "text, letters, readable writing, logo, watermark, brand, face, child, distorted hands, extra fingers, extra hands, low quality".

| File | Prompt | Still seed | How it looks |
|---|---|---|---|
| A2 `video/hd/5bt_bkA2_friends_cheer_tv_..._hd.mp4` | Seen from behind, two adult friends on a sofa raising their arms in joy toward a television that shows only a soft green blur, dark living room at night (+ realism and safety words) | 22 | Good, all 5 s: two friends from behind, arms up, green TV, steady |
| A3 `video/hd/5bt_bkA3_phone_lights_icedtea_..._cut_hd.mp4` | A smartphone lying face up on a wooden table lights up with a plain glowing shape and no text, a glass of Thai iced tea with ice beside it, warm evening light, no people (+ realism words) | 33 | Fair: phone and iced tea on a wooden table, warm light; the phone stays dark (it does not light up). Cut to 46 frames (1.9 s; the slow file is longer): after that a spoon-like object comes in from the right |
| A4 `video/hd/5bt_bkA4_window_fireworks_phone_..._cut_hd.mp4` | A dark window at night with soft out-of-focus fireworks far away over a city, the dark silhouette of an adult hand holding a smartphone in front of the window (+ realism and safety words) | 11 | Good: a hand holds a phone at a big window, fireworks bloom over the city lights; the phone shows a soft sky picture, nothing readable. Cut to 70 frames (2.9 s): later a blue blob appears at the bottom |
| A1 `video/hd/5bt_bkA1_hands_phone_streetfood_..._hd.mp4` | Adult hands holding a smartphone at a busy night street-food stall in Bangkok, warm string lights, plate of noodles on the table (+ realism and safety words; still remade twice, earlier phone screens showed a camera view with readable bits) | 111 | Good, all 5 s: two hands frame a phone over a plate of noodles under warm lights; the screen shows the food, nothing readable; blurred people far behind, no faces |
