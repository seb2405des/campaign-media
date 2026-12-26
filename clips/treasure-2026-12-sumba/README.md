# TREASURE parts, Sumba (shared memory note #1610)

Shots and music only. Made on the laptop (RTX 4070 8 GB) with the free pipeline (`seb2405des/free-video-tools`).
**Nothing posted**; the finished film is assembled privately and Seb approves it first.

**Shots:** Wan 2.2 TI2V-5B (Apache 2.0), 704×1280, 49 frames (2 s at 24 fps), 30 steps, CFG 5, uni_pc / simple, shift 8,
ComfyUI `--lowvram`. Every prompt ends with "No people, no faces, no readable text, no logo, no modern objects,
photorealistic, natural light, calm slow camera movement." Negative prompt: the usual one plus "person, diver, plastic,
engine, modern objects".

| File | Time | Honest line |
|---|---|---|
| `video/5b_tr_A_wooden_block_rope_underwater_704x1280_49f_seed4242.mp4` | 8.8 min | Strong: weathered wooden block on a thick hemp rope hangs in clear blue water, bright rippling surface above, nothing modern; it sits fairly close under the surface rather than "well below" |
| `video/5b_tr_A_wooden_block_rope_underwater_704x1280_49f_seed1111.mp4` | 9.7 min | Good: dark weathered block hanging dead still on a thin rope, strong rippling surface above. Catch: a sandy floor with light patterns shows at the bottom, so the water looks shallow (weaker for "the sea is deeper than the rope"); seed 4242 has no floor |
| `video/5b_tr_B_iron_chest_sinking_704x1280_49f_seed4242.mp4` | 8.6 min | Good: old riveted iron-banded chest with a thick rope knotted over it, light rays from above, nothing modern. Catch: it drifts and turns rather than clearly sinking, and the water is a strong teal |
| `video/5b_tr_B_iron_chest_sinking_704x1280_49f_seed1111.mp4` | 8.4 min | Good: dark riveted iron box on a taut rope rising out of frame, light rays, green depth below; reads as "tied to a rope" very clearly. Catch: more box than chest (no lid line), and it hangs rather than sinks |
| `video/5b_tr_C_iron_chest_sea_floor_704x1280_49f_seed4242.mp4` | 9.5 min | Good: old dark chest with iron bands and a rounded lid on rippled sand in deep blue light, a rope rises out of frame, nothing modern. Catches: the rope lies beside the chest rather than being tied to it, and near the end it swings sideways instead of straight up |
| `video/5b_tr_D_sailing_boat_squall_704x1280_49f_seed4242.mp4` | 9.4 min | Usable and dramatic: old wooden boat heeled far over in a grey squall, misty hills, white water, nobody visible (checked close up). Not as asked: two bare masts instead of one with a sail, hills green not dry, and the hull looks broken, so it reads as a boat going down |
| `video/5b_tr_E_tropical_coast_sunrise_704x1280_49f_seed4242.mp4` | 9.3 min | Good and calm: bare dry brown hills, a low flat green island, still golden water, soft hazy light, nothing modern. Catch: it reads more desert than tropical, and no river mouth is visible |

**Music:** ACE-Step 1.5 (MIT), turbo + 0.6B LM, 8 steps, 30 s, 4 seeds, prompt "Instrumental, no vocals. Slow dark cinematic
underwater mystery, low strings, soft deep pulse, one lonely bell like note, quiet tension, no drums at the start,
gentle rise at 12 seconds." Notes from the loudness of each second, not judged by ear.

| File | Honest line |
|---|---|
| `music/treasure_underwater_mystery_seed404.wav` ★ | **Longest calm start**: very quiet for 9 s, rises from 10 s, fuller from 14 s, hard stop at 28 s. Used in the film |
| `music/treasure_underwater_mystery_seed101.wav` | swells at 3 s, dips at 5 s and 20 to 23 s, fades out at 28 s |
| `music/treasure_underwater_mystery_seed202.wav` | loud hit at 4 s and 14 s, fades from 21 s, silent from 25 s |
| `music/treasure_underwater_mystery_seed303.wav` | even level from the start, no calm opening, hard stop at 27 s |
| `video/5b_tr_F_block_floats_rope_down_704x1280_49f_seed4242.mp4` (extra, #1672) | 10.8 min | Rope goes DOWN, as asked: a rough wooden block sits just under the bright rippling surface and a thin rope runs straight down into dark deep blue. Catches: a second thin rope also runs UP from the block to the surface (crop from just above the block, or it looks tied to something above), the rope is thin rather than thick, and the surface line is very sharp, like a split view |
| extra F, seed 1111 (#1672) | LEFT OUT | 10.6 min | Left out: the block hangs on a rope that runs both up and down, the rope is smooth bright white (looks modern, synthetic), and it reads as seen from above the water, not under the surface. Seed 4242 is the one to use |
