# TREASURE clip 2: parts (request #1639)

Shots: Wan 2.2 TI2V-5B (Apache-2.0) in ComfyUI on the laptop card, 704x1280, 49 frames (about 2 s at 24 fps), 30 steps, CFG 5,
uni_pc / simple, shift 8. Every prompt ends with "No people, no face, no logo, no readable text, nothing modern."
Negative prompt adds: modern ship, engine, plastic, diver, coin with a face, cartoon, painting.
Prompts are word for word from the order. Takes that fail the check are left out and listed here.

| Shot | Prompt (start) | File | Render | Honest line |
|---|---|---|---|---|
| A | "A heavy old wooden chest with iron bands sinks into a wide muddy brown river, water closes over it, bubbles and rings spread…" | `video/5b_t2_A_iron_chest_sinks_river_704x1280_49f_seed4242.mp4` | 9.4 min | Good: a solid old chest with dark iron bands sits low in fast muddy brown water with white foam around it, low warm light, nothing modern. Catch: it settles and tilts rather than going fully under; the water does not close over it |
| A | (same) | `video/5b_t2_A_iron_chest_sinks_river_704x1280_49f_seed1111.mp4` | 8.9 min | Stronger of the two: the iron-banded chest tips on end and plunges into smooth muddy brown water, foam and wide rings spread, seen from above. Catch: it is still half out at the last frame |
| B | "A heavy old wooden chest with iron bands, dripping wet, is pulled up out of muddy brown river water by thick tight ropes, water pours off it…" | `video/5b_t2_B_chest_pulled_up_ropes_704x1280_49f_seed4242.mp4` | 9.4 min | Strong and on brief: the riveted chest rises on thick ropes, water streams off and gushes out at the end, green riverbank behind, nobody. Catch: the chest looks large, more trunk than small chest |
| B | (same) | `video/5b_t2_B_chest_pulled_up_ropes_704x1280_49f_seed1111.mp4` | 9.3 min | Close and detailed: wooden planks, iron straps and two thick ropes fill the frame over brown water. Catch: it barely rises and little water pours off, so seed 4242 has more action |
| E | "Seen from high above, a very wide brown river winds through flat green rice fields, beside it an old dry bend of the river lies like a pale curved scar…" | seed 4242, LEFT OUT | 9.3 min | Left out: a dirt road on the bank, a small white structure and distant buildings with a tower (all against "no roads, no buildings"), and no old dry bend. Retried once with a simpler prompt (wild marsh, horseshoe-shaped dry old river bed), seed 2468 |
| C | "Close-up of an open old wooden chest full of rough long silver bars, wet mud on the metal, soft light slides over the silver…" | `video/5b_t2_C_open_chest_silver_bars_704x1280_49f_seed4242.mp4` | 9.5 min | Rich hero picture: an open old wooden chest packed with rough cast silver bars, black background, warm side light. Catch: clean and dry (no mud), almost no motion, so it needs a push in the edit |
| F | "Low close view over dry cracked river mud with a few green rice plants at sunset, warm light, long shadows…" | `video/5b_t2_F_dry_cracked_mud_sunset_704x1280_49f_seed4242.mp4` | 9.7 min | Good: deep cracked golden mud in front, a band of green rice and far hills behind, warm sunset light, nobody, nothing modern. Catch: the rice is a field behind rather than a few plants in the mud, and the push is very slight |
| D | "An old wooden river boat with one big square sail on a very wide calm brown river, morning mist, flat green banks far away…" | `video/5b_t2_D_river_boat_square_sail_704x1280_49f_seed4242.mp4` | 8.7 min | On brief: a small old wooden boat with one pale square sail moves across a huge calm brown river, thin green bank far off, white mist above; nobody on deck (checked close up, the red shape is a cabin). Catch: the top half is plain white sky |
| E (retry) | "Seen from very high above, a very wide brown river curves through flat wild green marsh and fields, right beside it a pale dry curved old river bed…" (simpler retry) | `video/5b_t2_E2_aerial_river_wild_704x1280_49f_seed2468.mp4` | 9.4 min | Right this time: from high above, a brown river winds through wild green land with a long pale dry sandy channel right beside it, soft mist, no roads or buildings. Catch: the river is narrow rather than very wide, and the dry bed runs alongside instead of a separate horseshoe |

**Music:** ACE-Step 1.5 (MIT), turbo + 0.6B LM, 8 steps, 36 s, 4 seeds, prompt from the order: "Instrumental, no vocals. dark cinematic
adventure, slow heavy low drums like rope and muscle, deep strings, a hard hit at 1 second, a full stop at 18 seconds with one lonely
bell, then a quiet warm ending". Notes from the loudness of each second, not judged by ear.

| File | Honest line |
|---|---|
| `music/clip2_music_36s_seed101.wav` ★ | The only one with a real drop near the asked stop: about 20 dB down at 19 s for one second, then back. Loud and even otherwise, fades from 27 s, silent from 30 s |
| `music/clip2_music_36s_seed303.wav` | Strongest hit at the very start (0 s), pulsing peaks about every 6 s, hard stop at 27 s |
| `music/clip2_music_36s_seed404.wav` | Softer first 3 s, dip at 13 s, long fade from 25 s, silent from 31 s |
| `music/clip2_music_36s_seed202.wav` | Even all through, no hit and no stop, fades from 23 s, silent from 31 s |
