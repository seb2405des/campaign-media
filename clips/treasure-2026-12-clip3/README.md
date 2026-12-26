# TREASURE clip 3: parts (request #1639)

Shots: Wan 2.2 TI2V-5B (Apache-2.0) in ComfyUI on the laptop card, 704x1280, 49 frames (about 2 s at 24 fps), 30 steps, CFG 5,
uni_pc / simple, shift 8. Every prompt ends with "No people, no face, no logo, no readable text, nothing modern."
Negative prompt adds: modern ship, engine, plastic, diver, coin with a face, cartoon, painting.
Prompts are word for word from the order. Takes that fail the check are left out and listed here.

| Shot | Prompt (start) | File | Render | Honest line |
|---|---|---|---|---|
| A | "Under clear shallow sea water, an old open wooden chest full of small round silver coins stands between dark rocks, light rays dance over the coins…" | seed 4242, LEFT OUT | 9.6 min | Left out: the chest is a shiny new varnished box with a brass clasp, like a toy or gift box, and it sits on a rock above the water line instead of under water |
| A | (same) | seed 1111, LEFT OUT | 9.7 min | Left out for the same reason: a new varnished box full of coins sitting on a dry rock, water behind it, not under it. Retried once with a simpler prompt (fully under water, old rotted chest with algae, coins spilling onto rocks), seed 2468 |
| B | "An old wooden sailing ship with torn sails in a violent storm close to a dark rocky tropical coast, huge white waves, spray, low black clouds…" | `video/5b_t3_B_ship_storm_rocky_coast_704x1280_49f_seed4242.mp4` | 9.9 min | Usable and moody: an old ship pushes through white breaking water close to a black rocky headland, grey storm sky, nobody visible. Catch: rough rather than violent, the sails are whole, not torn, and there are no huge waves |
| B | (same) | `video/5b_t3_B_ship_storm_rocky_coast_704x1280_49f_seed1111.mp4` | 9.8 min | Darker and more threatening: a small old ship right beside low brown rocks, white surf bursting around it, black rain sky, nobody visible; it moves toward the rocks. Catch: low rocks, not a tall coast, sails whole |
| F | "A calm tropical bay at sunrise, clear shallow water over dark rocks, soft small waves, palm trees at the side, no boats, no buildings, no people…" | `video/5b_t3_F_calm_bay_sunrise_704x1280_49f_seed4242.mp4` | 9.2 min | Calm and clean: clear blue-green water over dark rocks, a palm point with black boulders, pink dawn on the horizon. Catch: two tiny boat-like specks on the far horizon at the left (about 10 px, around y 560 of 1280); crop to the lower water part or blur them |
| C | "Extreme close-up of a thick old wet hemp rope pulled very tight in a storm, its strands tear and it snaps, water drops fly, dark blue light…" | `video/5b_t3_C_rope_snaps_storm_704x1280_49f_seed4242.mp4` | 9.5 min | Good texture: a wet hemp knot in dark blue light, strands fraying and sticking out, fine drops flying. Catch: it frays and shifts but does not visibly snap within the 2 s |
| D | "A small old wooden barrel used as a float, tied to a new pale rope, rises and falls on rough grey sea in heavy rain, close to the water surface…" | `video/5b_t3_D_barrel_float_rough_sea_704x1280_49f_seed4242.mp4` | 9.5 min | On brief: a small banded wooden barrel on a pale knotted rope tilts and bobs in grey choppy water, misty sky, close to the surface, nothing modern. Catch: no visible rain, and the sea is choppy rather than rough |
| G | "A dark wooden desk lit by one candle, a white feather pen beside an ink pot and a blank sheet of old paper, warm light flickers, no hands, no people, nothing written…" | `video/5b_t3_G_candle_desk_blank_paper_704x1280_49f_seed4242.mp4` | 9.9 min | Good and on brief: one candle, a white quill standing in a small ink pot, a blank sheet of old paper on a dark polished desk, black background; the paper is blank (checked), no hands. Catch: the candle looks modern (smooth pillar candle) and the flame barely flickers |
| A (retry) | "Fully under water, seen from the side near the sea floor: an old rotted dark wooden chest, weathered and covered in green algae, lid broken open, small silver coins spill out onto dark rocks…" (simpler retry) | `video/5b_t3_A2_rotted_chest_underwater_704x1280_49f_seed2468.mp4` | 10.5 min | Right this time and a real hero shot: an old dark chest thick with green algae sits open on rocky sea floor, small silver coins inside, strong sun rays from the surface, blue water. Catch: the coins stay in the chest rather than spilling onto the rocks, and they are small in frame |

**Music:** ACE-Step 1.5 (MIT), turbo + 0.6B LM, 8 steps, 36 s, 4 seeds, prompt from the order: "Instrumental, no vocals. stormy dark
cinematic opening with low drums and strings, a hard hit at 1 second, the storm falls away at 15 seconds to one soft held note like a
candle lit room, then a slow warm rise and a clean ending". Notes from the loudness of each second, not judged by ear. None of the four
falls away at 15 s, so the quiet "candle" moment has to be cut in the edit (duck or stop the music there).

| File | Honest line |
|---|---|
| `music/clip3_music_36s_seed202.wav` ★ | Loudest hit at the very start (0 s), restless up and down all through, fades from 29 s, silent from 32 s |
| `music/clip3_music_36s_seed303.wav` | Strong from the start, short dips at 5 and 10 s, steady after, fades from 31 s, ends at 33 s |
| `music/clip3_music_36s_seed101.wav` | Hit at 0 s, dip at 1 and 3 s, steady loud middle, softer from 28 s, ends at 33 s |
| `music/clip3_music_36s_seed404.wav` | Quiet first 5 s, big entry at 5 s, loud and even after, hard stop at 31 s |
