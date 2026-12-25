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
