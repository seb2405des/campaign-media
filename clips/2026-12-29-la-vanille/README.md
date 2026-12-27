# La Vanille film (AGENT 2, notes #1930 and #1931): parts from the CLI

Made on the laptop (RTX 4070 8 GB) with free tools. **Nothing was posted.** Agent 2 assembles the film with La Vanille's own pictures; Seb gives his go before anything goes out.

## Music: ACE-Step 1.5 (Apache 2.0), `music/`

Two takes, 20 s, instrumental. Prompt: "Instrumental, no vocals. Chic French house, about 112 bpm: warm round bass, crisp finger snaps, soft filtered chords, light elegant groove, smooth and stylish like a luxury dessert boutique. Clean start, clean ending." Four seeds made (101, 202, 303, 404); kept **seed 303** (fullest, -14.4 LUFS) and **seed 404** (-15.4 LUFS), both even all through. Lay under the voice at about -14 dB.

## Voice: VoxCPM2 (Apache 2.0), one invented woman for both languages

No real person's voice, not Tonce. Designed from words only ("A warm, calm adult woman, soft smooth elegant voice with a gentle smile, premium advert narrator"), English line 1 in 4 seeds; the clearest take (seed 11, `voice_en/_voice_design_ref_seed11.wav`) is the reference for every line, English and Thai, so it stays one character. Four takes per line, best Whisper large-v3-turbo read-back kept. Line 5 in English uses the correction ("Visit a shop, or get it on Grab.").

### English, `voice_en/`
All five heard exactly as written.

| File | Line | Seed | Length | Whisper heard | Similarity |
|---|---|---|---|---|---|
| `voice_en/L1.wav` | This ice cream was made for five-star hotels. | 11 | 2.89 s | This ice cream was made for five-star hotels. | 1.00 |
| `voice_en/L2.wav` | French cream. Fresh milk. Vanilla from Madagascar. | 11 | 5.06 s | French cream, fresh milk, vanilla from Madagascar. | 1.00 |
| `voice_en/L3.wav` | Small batches, made right here, in Bangkok. | 11 | 3.36 s | Small batches, made right here, in Bangkok. | 1.00 |
| `voice_en/L4.wav` | Now it's for you too. | 11 | 1.42 s | Now it's for you, too. | 1.00 |
| `voice_en/L5.wav` | Visit a shop, or get it on Grab. | 11 | 2.08 s | Visit a shop or get it on Grab. | 1.00 |

### Thai, `voice_th/`
L3 to L5 heard as written. L1: Whisper writes 5 for ห้า and ไอสกรีม for ไอศกรีม (spelling only). L2 is the hardest line: heard as "ครีมฟรั่งเศษ น้มสด วานิล่าจากมัดกัสก้า", sound-alikes of ฝรั่งเศส, นมสด, วานิลลา, มาดากัสการ์; if a Thai speaker hears it as wrong, say so and I re-take it.

| File | Line | Seed | Length | Whisper heard | Similarity |
|---|---|---|---|---|---|
| `voice_th/L1.wav` | ไอศกรีมที่ทำให้โรงแรมห้าดาว | 33 | 2.93 s | ไอสกรีมที่ทำให้โรงแรม 5 ดาว | 0.89 |
| `voice_th/L2.wav` | ครีมฝรั่งเศส นมสด วานิลลาจากมาดากัสการ์ | 44 | 4.77 s | ครีมฟรั่งเศษ น้มสด วานิล่าจากมัดกัสก้า | 0.82 |
| `voice_th/L3.wav` | ทำทีละน้อย สดใหม่ ในกรุงเทพฯ | 11 | 3.01 s | ทำทีละน้อย สดใหม่ในกรุงเทพ | 0.98 |
| `voice_th/L4.wav` | วันนี้ คุณก็กินได้แล้ว | 11 | 1.75 s | วันนี้คุณก็กินได้แล้ว | 1.00 |
| `voice_th/L5.wav` | แวะที่ร้าน หรือสั่งผ่าน Grab | 11 | 2.76 s | แวะที่ร้านหรือสั่งผ่าน Grab | 1.00 |

## Sounds, `sounds/`
Honest note: free CC0 sounds that match were hard to get without a login. **`tub_set_down.wav`** is a real recording (TinyWorlds, OpenGameArt, CC0 1.0: a cup set on a table, so a little harder and brighter than a cardboard tub). **`lid_pop.wav`, `scoop_curl.wav`, `spoon_through_ice_cream.wav` are synthetic stand-ins** made by the CLI in code (no recording, free to use): fine as a soft layer under music, not as hero sounds. Better real CC0 sounds that need one click by a person on BigSoundBank are listed in `sounds/CREDITS.json`; drop them in and I trim and level them.

## Ingredient shots (#1931), `video/hd/`
Coming tonight: SDXL still (best of 4 seeds) animated with Wan 2.2 TI2V-5B Turbo, 5 s, RealESRGAN to 1080x1920, two takes per shot.

| File | Prompt | Still seed | How it looks |
|---|---|---|---|
| 1a `video/hd/5bt_lv2_vanilla_pink_..._seed4242_i2v_hd.mp4` | Split vanilla pod on deep pink, black seeds spilling, a steel knife tip in the slit (+ premium dessert commercial, macro, slow motion, no hands, no text) | 11 | Good, all 5 s: the knife tip moves along the open pod, seeds glisten, deep pink |
| 1b `video/hd/5bt_lv2_vanilla_pink_..._seed4243_i2v_cut_hd.mp4` | same prompt | 22 | Good start: a knife comes in and splits the pod, seeds spill. Cut to 46 frames (1.9 s): after that the pod opens into unreal green leaves |
| 3a `video/hd/5bt_lv2_choc_brown_..._seed4242_i2v_hd.mp4` | A thick bar of dark chocolate breaking, glossy splinters and crumbs flying, deep warm brown background (+ same style words) | 11 | Good, all 5 s: crumbs and splinters rain down onto a stack of broken dark chocolate |
| 3b `video/hd/5bt_lv2_choc_brown_..._seed4243_i2v_cut_hd.mp4` | same prompt | 22 | Good: crumbs falling on a tall stack of broken chocolate. Cut to 55 frames (2.3 s): later a blue blob flashes in |
| 5a `video/hd/5bt_lv2_pistachio_green_..._seed4242_i2v_hd.mp4` | Shelled green pistachios falling and bouncing onto a white marble slab, deep green background (+ same style words) | 11 | Good, all 5 s: pistachios tumble onto a heap on marble, green top |
| 5b `video/hd/5bt_lv2_pistachio_green_..._seed4243_i2v_hd.mp4` | same prompt | 44 | Good, all 5 s: a shower of pistachios falls onto a pile on grey marble (less green behind) |
| 2a `video/hd/5bt_lv2_cream_black_..._seed4242_i2v_hd.mp4` | A thick stream of liquid white cream pouring into a glossy pool, splashing and folding, on pure black (+ same style words; still remade once, first stills looked like satin) | 77 | Good, all 5 s: thick cream falls and folds into a creamy pool, droplets on black |
| 2b `video/hd/5bt_lv2_cream_black_..._seed4243_i2v_hd.mp4` | same prompt | 55 | Good, all 5 s: a crown splash of cream, then a thin stream pours in; grey background, not black |
| 4 `video/hd/5bt_lv2_mango_yellow_..._seed4243_i2v_hd.mp4` | A ripe mango cheek, hedgehog cut, flesh scored into cubes, skin visible, juice, a steel knife beside it, bright yellow background (+ same style words; still remade once) | 55 | Fair, all 5 s: a plain knife slides into a mango half and the cubes fall open, juice runs; no hand. Only one take: the other showed a hand and letters on the knife, left out |
| 6a `video/hd/5bt_lv2_caramel_amber_..._seed4242_i2v_hd.mp4` | Liquid golden caramel drizzling from above in a thin stream, coiling into a shiny puddle, warm amber background (+ same style words; still remade once) | 77 | Good, all 5 s: caramel runs off a spoon into a rippling golden pool |
| 6b `video/hd/5bt_lv2_caramel_amber_..._seed4243_i2v_hd.mp4` | same prompt | 55 | Good, all 5 s: a glossy caramel drop hangs and pours in a long thread onto a plate; pale background |
