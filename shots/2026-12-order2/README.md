# ORDER 2 (shared memory note #1613, Agent 2): music for four 15-second site clips

ACE-Step 1.5 (MIT), turbo DiT + 0.6B LM, 8 steps, 30 s, instrumental, on the laptop (RTX 4070 8 GB), 25 Dec 2026.
4 seeds per mood (101, 202, 303, 404), each with the exact prompt from #1613. `music/` has each track as WAV plus an MP3 to listen to.
**Nothing posted.**

**How the notes were made:** from the loudness of each second (`run_log.json` has the raw numbers), checked by eye;
not judged by ear. "Opens up" = where the level steps up and stays up. "Hard stop" = full level, then silence within a
second (fine for a cut, not a musical ending). "Fades" = a natural ending of several seconds.
Honest overall: most tracks open up at **8 to 12 s**, not at the 4 s asked; for a 15 s clip, start the track a few
seconds in, or pick the ones marked ★.

| Track | Opens up | Ending | Note |
|---|---|---|---|
| a_sgtennishub_seed101 | no lift, steady groove from 0 s | hard stop at 28 s | even throughout |
| a_sgtennishub_seed202 | no lift, steady from 0 s | hard stop at 28 s | even throughout |
| a_sgtennishub_seed303 ★ | quiet start, opens up at **9 s** | hard stop at 29 s | clearest lift of the four; start at 5 s for a 4 s build in a 15 s clip |
| a_sgtennishub_seed404 | slow build 0 to 12 s | drops at 24 s, fades to 30 s | longest build, natural ending |
| b_builtformatch_seed101 | opens up at **10 s** | short fade at 29 s | strong second half |
| b_builtformatch_seed202 ★ | gaps at 1 and 3 s, full beat at **4 s** | hard stop at 28 s | the only one that opens up at 4 s as asked |
| b_builtformatch_seed303 | steady, small lift at 16 s | hard stop at 28 s | flat |
| b_builtformatch_seed404 | opens up at **9 s** | hard stop at 28 s | |
| c_dinehub_seed101 ★ | groove from 0 s | **fades 24 to 28 s** | natural ending |
| c_dinehub_seed202 | full groove from 0 s | hard stop at 29 s | loudest, busiest |
| c_dinehub_seed303 | groove from 0 s, one drop at 11 s | hard stop at 27 s | |
| c_dinehub_seed404 | groove from 0 s | hard stop at 29 s | |
| d_medihub_seed101 | opens up at **12 s** | **fades 23 to 28 s** | natural ending |
| d_medihub_seed202 | small lift at 16 s | fades 23 to 26 s | calmest |
| d_medihub_seed303 ★ | opens up at **8 s** | **fades 24 to 27 s** | best balance of calm start and lift |
| d_medihub_seed404 | lift at 8 s | hard stop at 29 s | **much quieter than the rest** (about 10 dB); weakest |

First strong hit (from the level curve, rough): a 1.1/1.4/2.8/0.7 s, b 9.6/2.3/2.3/0.5 s, c 3.0/1.2/0.7/1.1 s,
d 2.0/1.5/1.3/8.5 s (seeds 101/202/303/404). Generation: about 25 s per track after a 32 s model load.
