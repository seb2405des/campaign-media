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
