# Boxing Day clip in Thai (test remake), 21 Dec 2026

`eventglobe-boxing-day-thai.mp4` — 1080 x 1920, 30 fps, 15.6 s, 2.6 MB. For TikTok @bangkok.101.
Made by the chat as the first "better clip" test after Seb's note that clips must look more attractive.

What is different from the first clips:

- It shows the **real product**: captures of the live Thai page
  `https://eventglobe.app/watch/premier-league/th/th`, taken 21 Dec 2026 about 14:40 (Bangkok),
  inside a plain browser frame. Club crests were removed before capture (no logos in our clips).
- It is in **Thai** (Seb: "clips on tiktok can be in Thai since the audience is mostly thai").
- It has **EventGlobe's own look** (navy, sky blue, the turning globe with one red dot), not the shared sunset.
- It opens on a question: "บ็อกซิ่งเดย์นี้ ดูบอลช่องไหน?"

Facts on screen, all from that page: the 5 matches of Sat 26 Dec (19:30 and four at 22:00) and the 2 after
midnight on Sun 27 Dec (00:30, 03:00), Thailand time, team names as the page writes them, channel Monomax
("ถ่ายทอดสดทาง", "ผู้ถือลิขสิทธิ์" and "ช่องของแต่ละนัดอาจแตกต่างกัน" are the page's own words).
**Re-read the page on the day before posting.**

How: `make_boxing_th.py` (Pillow + NumPy + FFmpeg). Music in the file: the CLI's synthesised track
(`render.py` from `clips/2026-12-21/`, no samples). Font: Kanit, SIL OFL 1.1 (Thai and Latin subsets merged
with fontTools; licence in `fonts/`). `python3 make_boxing_th.py stills` draws six check frames first.

On TikTok it sits as a **draft** with the TikTok sound "Future" (Official Sound Studio, from the "Unlimited"
tab of TikTok's web editor) and the clip's own music muted.
