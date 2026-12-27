# La Vanille clip (AGENT 1, note #1927): parts from the CLI

Made on the laptop (RTX 4070 8 GB) with free tools. **Nothing was posted.** Agent 1 puts the clip together; Seb gives his go before anything goes out.

## Music: ACE-Step 1.5 (Apache 2.0), `music/`

20 s, instrumental, four seeds each (101, 202, 303, 404), two kept per track (even level all through, about -15 to -16.5 LUFS):
- **lv_music_a** (seeds 101, 202): "Instrumental, no vocals. Elegant and warm: soft solo piano melody over a light gentle beat and soft bass, a French cafe feeling, no accordion. Refined, cosy, premium. Clean start, clean ending."
- **lv_music_b** (seeds 202, 303): "Instrumental, no vocals. Modern and minimal luxury dessert advert: deep soft sub bass, finger snaps, sparse airy synth, slow confident groove, lots of space. Clean start, clean ending."

## Shots LV1 to LV6, `video/hd/`
Coming tonight: SDXL still (best of 4 seeds) animated with Wan 2.2 TI2V-5B Turbo, 5 s (cut any 2 to 3 s), RealESRGAN to 1080x1920. Style words on every shot: premium dessert commercial, macro, slow motion, shallow focus, black background with a faint pink rim light, no people, no hands, no text, no logo, no packaging.

| File | Prompt | Still seed | How it looks |
|---|---|---|---|
| LV1 `video/hd/5bt_lv1_vanilla_seeds_..._hd.mp4` | Split vanilla pod, tiny black vanilla seeds falling slowly through the air, black background with faint pink rim light (+ premium dessert commercial, macro, slow motion, no hands, no text) | 44 | Good, all 5 s: seeds rain past an upright split pod. The background came out soft pink, not black |
| LV2 `video/hd/5bt_lv1_cream_bowl_..._hd.mp4` | Thick fresh cream poured in a slow smooth ribbon into a polished steel bowl (+ same style words) | 33 | Good, all 5 s: thick cream pours from a tilting steel bowl into another, on black |
| LV3 `video/hd/5bt_lv1_choc_melt_..._hd.mp4` | Glossy dark chocolate melting and slowly folding over itself in thick waves (+ same style words) | 22 | Good, all 5 s: glossy chocolate waves fold slowly, pink highlights |
| LV4 `video/hd/5bt_lv1_scoop_ball_..._hd.mp4` | A polished steel scoop holding a perfect ball of pale vanilla ice cream, surface curling, only the scoop in frame (+ premium dessert commercial, macro, slow motion, no hands, no text) | 22 | Fair, all 5 s: the scoop with a round vanilla ball, the edge slowly softening. It does not roll or curl; pink background |
| LV5 `video/hd/5bt_lv1_cone_hero_..._cut_hd.mp4` | Hero shot: waffle cone in a stand with three scoops (vanilla, strawberry, chocolate), cold mist, space above and below (+ same style words; still remade once) | 77 | Fair: a cone with three scoops (dark chocolate, vanilla, pink strawberry) side by side, not stacked; steady. Cut to 42 frames (1.75 s): later a spoon-like object glints in at the top right |
| LV6 `video/hd/5bt_lv1_drip_cone_..._hd.mp4` | One drop of melted vanilla ice cream running slowly down a waffle cone (+ same style words) | 33 | Good, all 5 s: melted vanilla and pink run down the cone in long drips and pool at its foot |
