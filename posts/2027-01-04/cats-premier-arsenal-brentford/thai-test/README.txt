CATS PREMIER, THAI VOICES, FIRST SAMPLE (#2392), Fri 1 Jan 2027. Five lines of QC's draft, three invented Thai voices (VoxCPM2 voice design, no reference, no imitation of anyone), picture = the v2 cover only.
VOICES: คุณหญิง (Smugsy) = posh, haughty lady, high, drawn out | ไอ้ถัง (Bins) = fast, hoarse street guy, market trader | ฟลัฟฟี่ (Fluffy) = pompous game show host. No pitch effect: tones left as spoken.
LINES (file, then what Whisper heard in Thai):
1 คุณหญิง เบรนท์ฟอร์ด เอาผึ้งมาสู้กับแมว  S_line01_seed44 | heard "เวนฟอร์ด เข้าก็มาสู้กับแมว": "Brentford" and "ผึ้ง" not clear yet, the weakest take
2 ฟลัฟฟี่ ไอ้ถัง! มีอะไรจะสั่งเสียไหม  F_line02_seed11 | heard "ไอ้ถาง มีอะไรจะสั่งเสียไหม"
3 ไอ้ถัง มี! เดือนที่แล้ว เรายันเสมอ 1-1 ไง  B_line03_seed22 | heard "มีเดือนที่แล้ว เรายันเสมอหนึ่งหนึ่งอ่ะ"
6 คุณหญิง ข้าวเที่ยง  S_line06_seed11 | heard "ข้าวที่ยัง" (a Thai ear must say if เที่ยง is clear)
11 ไอ้ถัง ถังใบนี้ บุกถล่มแมนยู 4-0 ถึงบ้าน!  B_line11_seed44 | heard "ทางใบนี่ บุกทลมแมนยู 40 ถึงบ้าน"
Each line had four takes (seeds 11/22/33/44); more takes or other voices on request.

ROUND 2 (#2404, Seb: "voices sound too adult in thai"): lighter, younger cartoon voices asked for, then the English cats' own chain: one fixed lift for the whole line with the formant shifted (tones keep their shape), Smugsy's filter, Bins's rasp, Fluffy's bass and compressor.
A = lifts คุณหญิง 1.28, ไอ้ถัง 1.30, ฟลัฟฟี่ 1.10 | B = 1.34, 1.38, 1.20 and 8% faster. cats-thai-voices-A.mp4, cats-thai-voices-B.mp4 (the cover with the three cats), under 14 s each.
WHISPER AFTER THE EFFECT (best of 5 or 10 takes a line, same takes in A and B except line 6):
1 heard "เบนฟอร์ดเอาพึ่งมาสู้กับแมว": Brentford close, but ผึ้ง is heard as พึ่ง in every take: please change the line or let the bee picture carry it
2 "ไอ้ถัง มีอะไรจะสั่งเสียไหม" word for word
3 "มี...เดือนที่แล้วเรายันเสมอหนึ่งหนึ่งไง" (B: "นี่เดือนที่แล้ว...")
6 heard "ข้าวที่ยัง" in every take and spelling: a Thai ear must say; a written card ข้าวเที่ยง over the bun would fix it in any case
11 "ทางใบนี้ บุกถลมแมนยู 40 ถึงบ้าน" (ถัง heard as ทาง)

ROUND 3 (#2424): C AND D, NEW VOICE DESIGNS AND NEW TAKES (not A/B shifted). Lines 1, 2, 3, 6, 11 one after the other on the three cats' picture. cats-thai-voices-C.mp4 17.0 s, cats-thai-voices-D.mp4 19.1 s. Line 1 is now เบรนท์ฟอร์ด ส่งฝูงผึ้ง มาสู้กับแมว.
METHOD: VoxCPM2 voice designed from words only (no reference, no known cartoon), 5 to 8 takes a line; each take is measured (librosa pyin), then moved as a whole to its target median, so Thai tones keep their shape; character tempo and filters; Whisper read-back after all that.
C "THREE CLEAR CHARACTERS": คุณหญิง snooty, drags the ends, slow (tempo 0.95) | ไอ้ถัง very hoarse, out of breath, too fast (tempo 1.12, heavy rasp) | ฟลัฟฟี่ deep ring announcer, drags the first name "ไอ้...ถัง", then flat and bored, a little ring echo.
D "COMPLETELY MAD": คุณหญิง tiny spoiled princess, quick and clipped (tempo 1.12) | ไอ้ถัง croaky little troublemaker who giggles before he speaks | ฟลัฟฟี่ far too deep and very slow (tempo 0.82).
MEASURED MEDIANS (Hz, after all effects), the file, and what Whisper heard:
C  คุณหญิง 348 (line 1), 354 (line 6) | ไอ้ถัง 221 (line 3), 225 (line 11) | ฟลัฟฟี่ 108
D  คุณหญิง 478 (line 1), 454 (line 6) | ไอ้ถัง 272 (line 3), 264 (line 11) | ฟลัฟฟี่ 82
CHECK 1, three cats at least 80 Hz apart inside one sample: C 351 / 223 / 108 = gaps 128 and 115; D 466 / 268 / 82 = gaps 198 and 186. PASS.
CHECK 2, every cat at least 20 per cent apart between C and D, and a different way of speaking: คุณหญิง +33 per cent (slow and sung v quick and clipped); ไอ้ถัง +20 per cent (223 v 268: just at the line; hoarse and rushing v giggling and choppy); ฟลัฟฟี่ -24 per cent (announcer v sleepy and slow). PASS, ไอ้ถัง only just.
CHECK 3, who speaks without the picture: by pitch alone the three never overlap in either sample; a Thai ear has to confirm the acting.
WHISPER:
C 1 C_S_line01_v1_seed454 "เป็นฟอดส่งฝูง ฮึ่ง มาสู้กับแมว" (0.80) | 2 C_F_line02_v0_seed454 "ไอ้...ท่าง...มีอะไรจะสั่งเสียไหม" (0.90) | 3 C_B_line03_v0_seed55 "นี่ เดือนที่แล้วเรายันเสมอหนึ่งหนึ่งไง" (0.95) | 6 C_S_line06_v0_seed22 "ข้าวที่ยัง" (0.90) | 11 C_B_line11_v0_seed454 "ทางใบนี้ บุกทลมแม่นยู 40 ถึงบ้าน" (0.86)
D 1 D_S_line01_v1_seed88 "เบรนฟอร์ด ส่งฟูง ฮึง มาสู้กับแมว" (0.92) | 2 D_F_line02_v0_seed99 "ไอ้ถังมีอะไรจะสั่งเสียมะ" (0.94) | 3 D_B_line03_v0_seed66 "มีเดือนที่แล้วเรายันเสมอหนึ่งหนึ่งไง" (1.00, with the giggle first) | 6 D_S_line06_v0_seed77 "ข้าวเทียง" (0.95) | 11 D_B_line11_v0_seed66 "ขั้งใบนี้ ปุกถลมเมนยู 40 ถึงบ้าน" (0.86)
OPEN POINTS: ผึ้ง is still not heard as ผึ้ง in any take of either version (Whisper hears ฮึ่ง / ฮึง / พึ่ง): a Thai ear must say; the bee picture and a card carry it in any case. ข้าวเที่ยง as before: the card. C's first Fluffy take (ไอ้ถังงงงง spelled out) broke down in every seed; the drawn-out name is acted now, not spelled.
