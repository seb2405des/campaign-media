# ScanHub101 "how it works" voice (#2081, changed by #2085), made by the CLI video desk, 30 Dec 2026 09:13

One invented woman's voice for both languages (our own reference take from order 3, not a real person; VoxCPM2, local, free).
4 takes per line; the best is `<line>.wav`, the second best `<line>_take2.wav`. Leading and trailing silence trimmed, nothing sped up.
Checked by Whisper large-v3-turbo read-back in the line's own language. No word was changed in any line.

| line | best take | max | Whisper heard |
|---|---|---|---|
| en_v0 | 4.51 s | 5 | Thinking about a laser in Bangkok? Here's how ScanHub 101 works. |
| en_v1 | 2.42 s | 3 | First, photograph what bothers you. |
| en_v2 | 2.40 s | 3 | Then answer a few short questions. |
| en_v3 | 6.72 s | 8 | You get the options Bangkok clinics use for it, the indicative cost, how many sessions, and the limits of each one. |
| en_v4 | 3.96 s | 5.5 | It's free, no account, and no clinic sees your photo unless you ask. |
| en_v5 | 2.12 s | 3 | ScanHub101.com |
| th_v0 | 5.49 s | 6 | คิดจะทำเลเซอร์ที่กรุงเทพอยู่ใช่ไหม มาดูว่า ScanHub 101 ใช้งานยังไง |
| th_v1 | 3.19 s | 3.5 | อย่างแรก ถ่ายรูปบริเวณที่คุณกังวล |
| th_v2 | 1.60 s | 3 | แล้วตอบแบบสอบถามสั้น ๆ |
| th_v3 | 7.99 s | 9 | คุณจะได้ตารางเปรียบเทียบทางเลือกการรักษา ค่าใช้จ่ายโดยประมาณ จำนวนครั้งที่ต้องทำ และข้อจำกัดของแต่ละวิธี |
| th_v4 | 5.32 s | 6 | ฟรี ไม่ต้องสมัครสมาชิก และไม่มีคลินิกไหนเห็นรูปของคุณ เว้นแต่คุณขอ |
| th_v5 | 2.15 s | 3 | ScanHub101.com |

Sum of the six best takes, without gaps: English 22.1 s, Thai 25.7 s. With short gaps a film is about 24 s (EN) and 28 s (TH), a little over the 20 s plan.
Whisper writes the spoken "ScanHub one-oh-one dot com" / "สแกนฮับ วันโอวัน ดอทคอม" as "ScanHub101.com": the words are said as written.
