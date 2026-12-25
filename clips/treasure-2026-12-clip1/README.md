# TREASURE clip 1: parts (request #1639)

Shots: Wan 2.2 TI2V-5B (Apache-2.0) in ComfyUI on the laptop card, 704x1280, 49 frames (about 2 s at 24 fps), 30 steps, CFG 5,
uni_pc / simple, shift 8. Every prompt ends with "No people, no face, no logo, no readable text, nothing modern."
Negative prompt adds: modern ship, engine, plastic, diver, coin with a face, cartoon, painting.
Prompts are word for word from the order. Takes that fail the check (round coins, anything modern, a person) are left out and listed here.

| Shot | Prompt (start) | File | Render | Honest line |
|---|---|---|---|---|
| A | "Seen from above, a small brown cloth bag tied with cord drops into dark green sea water in the narrow gap between two old wooden ship hulls, big splash…" | `video/5b_t1_A_bag_splash_between_hulls_704x1280_49f_seed4242.mp4` | 11.6 min | Strong: top-down, the bag on its cord hits the dark green water between old wooden hulls, big white splash and flying drops, hard side light. Catch: four hulls, not two, and the bag hangs on the cord rather than falling free |
| A | (same) | `video/5b_t1_A_bag_splash_between_hulls_704x1280_49f_seed1111.mp4` | 9.6 min | Very close to the order: exactly two big old hulls with a narrow strip of dark green water, the bag swings down on its cord and splashes. Catch: low side angle, not from above, and the cord stays tied to the bag (it is lowered, not dropped) |
| B | "Under water, many thin oval gold plates sink and turn slowly in deep green sea water…" | seed 4242, LEFT OUT | 9.5 min | Left out: the plates are oval (good) but tiny and tinted green, so they read as specks or leaves, not glittering gold; flat for a hero shot |
| B | (same) | `video/5b_t1_B_oval_gold_plates_sinking_704x1280_49f_seed1111.mp4` | 9.0 min | Good: many plain gold plates turn and sink just under the surface, flashing in the light, green water going dark below, no faces or stamps on them (checked close up). Catch: they are smooth discs, oval in shape but thick-edged like coins rather than thin plates; the lower half of the frame is empty dark water |
| E | "Close-up of the sea floor, a few thin oval gold plates lie half buried in soft grey mud…" | seed 4242, LEFT OUT | 9.2 min | Left out: two big gold dishes lying on top of bright sand, not small plates half buried in mud; flat. Retried once with a simpler prompt (three small thin oval gold pieces half buried in dark mud, murky water), seed 2468 |
| C | "Under water, one small empty brown cloth bag, tied shut with cord at the top and torn open at the bottom, drifts slowly up…" | seed 4242, LEFT OUT | 9.1 min | Left out: clean and tied with cord, but the bag looks full and whole, which says the opposite of "empty and torn". Retried once with a simpler prompt (limp, flat, empty bag with a ragged tear), seed 2468 |
| F | "Close-up of a narrow wet wooden plank lying across the gap between the decks of two old wooden ships, dark water far below…" | `video/5b_t1_F_wet_plank_between_ships_704x1280_49f_seed4242.mp4` | 9.3 min | Moody and tense: two tall old wooden hulls, black water between them, one narrow plank, grey sky and rigging, nobody. Catch: the plank runs along the gap at water level (like a walkway) instead of across it between the decks, and it does not slide |
| D | "Two old wooden sailing ships with furled sails lie side by side at a wooden pier in a calm tropical bay, green hills behind…" | `video/5b_t1_D_two_ships_at_pier_704x1280_49f_seed4242.mp4` | 9.8 min | Pretty and calm: two old wooden ships side by side, low wooden pier with a roofed end, green hills, golden light, mirror water, nobody visible. Catch: the sails are set, not furled, and the camera barely moves |
| E (retry) | "Close-up at the dark sea floor, three small thin oval gold pieces lie half buried in soft dark grey mud, only their edges show, one glints as a faint light ray passes…" (simpler retry) | `video/5b_t1_E2_oval_gold_half_buried_704x1280_49f_seed2468.mp4` | 8.7 min | Right this time: three small oval gold pieces sunk into a dark sea floor, a soft beam of light slides across them, very moody. Catch: the gold is small in the frame and the top third is near-black, so it needs a crop or a slow push in the edit |
| C (retry) | "Under water, one limp, empty, flat brown cloth bag, still tied with cord at the neck, with a ragged tear along its bottom, drifts slowly upward…" (simpler retry) | `video/5b_t1_C2_limp_empty_bag_704x1280_49f_seed2468.mp4` | 9.8 min | Says "empty" clearly: a flat cloth bag, cord knotted at the top, frayed open bottom, nothing inside. Catch: it looks graphic rather than deep, lying flat on plain green with almost no motion, more like a cloth on a table than drifting up through water; best used short |

**Music:** ACE-Step 1.5 (MIT), turbo + 0.6B LM, 8 steps, 36 s, 4 seeds, prompt from the order: "Instrumental, no vocals. slow dark
cinematic mystery with a playful edge, plucked low strings, soft ticking pulse, one deep hit at 1 second, near silence at 12 seconds,
then a warm low rise and a clean ending". Notes from the loudness of each second, not judged by ear. None of them made the near
silence at 12 s, so the stop of all sound has to be cut in the edit.

| File | Honest line |
|---|---|
| `music/clip1_music_36s_seed404.wav` ★ | Quiet ticking for 10 s, then a hit about every 5 s (10, 15, 20, 25 s), fades out at 31 s, silent from 32 s. Most room for the voice and the cut |
| `music/clip1_music_36s_seed202.wav` | Quiet 5 s, big entry at 6 s, loud peaks at 14 and 21 s, fades from 27 s, silent from 29 s |
| `music/clip1_music_36s_seed101.wav` | Full from the start, even all through, fades from 29 s, ends at 34 s |
| `music/clip1_music_36s_seed303.wav` | Even level, lifts a little at 9 and 16 s, fades from 30 s, ends at 33 s |
