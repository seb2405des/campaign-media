# ORDER 3: Thai voice for "Guides, or diners?" (request #1649)

VoxCPM2 (Apache-2.0) on the laptop card, the same invented warm young woman as ORDER 1 (cloned from our own approved take seed 55,
never Tonce, never a real person). 5 takes a line (seeds 55, 11, 22, 33, 44), the best kept by a Whisper large-v3-turbo read-back,
sped up at most 1.12x and cut to the given length. All takes are in `takes/`, scores in `takes_scored.json`, the picks in `best.json`.
Made 26 Dec 2026, 09:25 Bangkok.

| Line | Text | Limit | File | Length | Seed | Whisper heard | Honest line |
|---|---|---|---|---|---|---|---|
| 1 | ร้านไหนดีที่สุดในกรุงเทพฯ | 1.8 s | `line01.wav` | 1.77 s | 55 | ร้านไหนดีที่สุดในกรุงเทพ | Clean |
| 2 | ไกด์ร้านอาหารแปดเจ้า เลือกร้านเดียวกัน | 2.4 s | `line02.wav` | 2.40 s | 55 | ใกล้ร้านอาหารแปดเจ้า เลือกร้านเดียวกัน | Fits. Whisper hears ไกด์ as ใกล้/ไกล in every take: the short final "d" of the loanword is soft. A Thai listener will most likely hear "guide" from context, but check by ear |
| 3 | แล้วคนกินล่ะ ว่ายังไง | 1.6 s | `line03.wav` | 1.60 s | 33 | แล้วคนกินละว่ายังไง | Clean |
| 4 | ให้แค่อันดับที่หกสิบสี่ | 1.8 s | `line04.wav` | 1.47 s | 55 | ให้แค่อันดับที่ 64 | Clean |
| 5 | แล้วอันดับหนึ่งล่ะ บิซู | 2.2 s | `line05.wav` | 1.67 s | 11 | แล้วอันดับหนึ่งล่ะ บิซู | Clean |
| 6 | เชื่อไกด์ หรือเชื่อคนกิน ดูได้ที่ dinehub101.com (read "dine hub one oh one dot com") | 3.2 s | `line06.wav` | **4.49 s** | 11 | เชื่อไกลหรือเชื่อคนกิน ดูได้ที่ www.dynehub101.com | **Too long**: no take came under 4.5 s (4.49 to 5.93 s), and 1.4x faster would sound rushed, so it is left uncut. The address is read right. A shorter line follows below as soon as it is recorded |

**Line 6 does not fit 3.2 s with the address spoken.** The CLI tried a shorter wording, "เชื่อไกด์ หรือคนกิน ดูที่ dine hub one oh one dot com",
5 takes: still 4.2 to 4.8 s (the address alone takes about 2 s). Best take kept as `line06b.wav` (seed 44, 4.54 s, Whisper: "เชื่อไก้หรือคนกินดูที่ www.dinehub101.com",
address right); all 6b takes are in `takes/`, scores in `takes_scored_6b.json`.

**Two ways to fit 3.2 s:**
- `line06_short_no_address.wav` (1.80 s, 40 ms fade): the asked line 6 cut right before the address, so the voice says only
  "เชื่อไกด์ หรือเชื่อคนกิน" (Whisper: "เชื่อไกล หรือเชื่อคนกิน") and dinehub101.com stays on screen as text. This is the CLI's recommendation.
- Or give line 6 a longer slot (4.5 s) in the edit and use `line06.wav` or `line06b.wav` as they are.
