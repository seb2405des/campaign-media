# READBACK: final/eventglobe-sunday-th-v1.mp4 (request #1620)

Whisper large-v3-turbo (Thai, on the laptop) listened to the **finished clip, voice over music**, on 25 Dec 18:48 Bangkok.
Each line was cut out of the mixed audio at its start time in `build.sh` (adelay), up to the next line, and
transcribed on its own. The whole clip was also transcribed in one go. Raw output: `readback_1620.json`.

| Line | Start | Expected | Whisper heard (line alone) | Similarity |
|---|---|---|---|---|
| L1 | 0.15 s | คืนวันอาทิตย์นี้ ดูบอลช่องไหน | คืนวันอาทิตย์นี้ดูบอนช่องไหน | 0.96 |
| L2 | 2.95 s | เชลซี บุกเยือน โคเวนทรี สามทุ่มตรง | เชลซี่ บุกเยือน โคเวนทรี 3 ทุ่มตรง | 0.92 |
| L3 | 5.62 s | แมนยู เปิดบ้านรับ ฟอเรสต์ ห้าทุ่มครึ่ง | แมนยู เปิดบ้านรับ ฟอร์เรสต์ 5 ทุ่มครึ่ง | 0.91 |
| L5 | 8.75 s | ทุกนัด ถ่ายทอดทางโมโนแมกซ์ | ทุกนัดถ่ายทอดทาง Monomax | 0.67 |
| L6 | 11.10 s | เพิ่มทุกนัดของทีมคุณลงปฏิทิน ในแตะเดียว ที่ eventglobe.app | เพิ่มทุกนัดของทีมคุณลงปฏิทินในแต่เดียว | 0.80 |

**Whole clip in one go:** คืนวันอาทิตนี้ ดูบอนช่องไหน เชลซี่ บุกเยือน Coventry 3 ทุ่มตรง แมนยู เปิดบ้านรับ Forest 5 ทุ่มครึ่ง ทุกนัดถ่ายทอดทาง Monomax เพิ่มทุกนัดของทีมคุณลงปฏิทินในแตะเดียวที่ Eventglobe.app

**Honest line: no word is lost under the music.** Every word of every line is heard. The lower scores are spelling only:
"3 / 5" written as digits, "Monomax", "Coventry" and "Forest" written in English, บอน for บอล (Whisper's usual spelling of
the spoken /l/ ending), and เชลซี่ with an extra tone mark. On L6 the line-alone pass stopped before "ที่ eventglobe.app"
(the cut ends at the clip's fade-out) and heard แตะ as แต่, but the whole-clip pass hears the full line, including
แตะเดียว and Eventglobe.app. One thing to know: the clip's music fade starts at 15.2 s while L6 is still finishing, so the
URL sits under the fade. It is clear, but it is the quietest part of the clip.
