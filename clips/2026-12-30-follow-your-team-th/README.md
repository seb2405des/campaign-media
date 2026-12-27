# Clip B "Ever forgotten kick-off?" (Thai, @bangkok.101): parts (request: shared memory note #1848)

Made on the laptop (RTX 4070 8 GB) with the free pipeline (VoxCPM2, ACE-Step 1.5, SDXL stills + Wan 2.2 TI2V-5B Turbo). **Nothing was posted.** Agent 1 assembles the clip.
Status: all parts ready, see the end of this file.

## Shots: Wan 2.2 TI2V-5B Turbo (Apache 2.0), `video/hd/`

Each shot: an SDXL still (4 seeds, best picked by eye) animated with Wan 2.2 TI2V-5B Turbo (4 steps, CFG 1), 121 frames = 5 s at 24 fps, then RealESRGAN x2 to 1080x1920. `_hd.mp4` is 24 fps; `_hd_slow.mp4` is the same take slowed. The order asks for 2 s: cut any 2 s you like.
Negative prompt: "text, letters, readable writing, logo, watermark, brand, face, child, distorted hands, extra fingers, extra hands, low quality".

| File | Prompt | Still seed | How it looks |
|---|---|---|---|
| B1 `video/hd/5bt_bkB1_asleep_sofa_tv_..._hd.mp4` | Seen from behind, an adult asleep slumped on a sofa in a dark living room at night, head tilted to one side, a television glowing out of focus in front with only a soft green blur on its screen (+ realism and safety words) | 33 | Good: man seen from behind slumped on a green sofa, green TV glow, slow push, no face, nothing readable |
| B2 `video/hd/5bt_bkB2_grab_phone_bedside_..._cut_hd.mp4` | Close: an adult hand grabs a smartphone in a hurry from a bedside table in a dark bedroom, the phone face shows only a plain soft glow, motion of the hand (+ realism and safety words) | 22 | Good: the hand grabs the phone from the bedside under a lamp and lifts it; screen dark, nothing readable. Cut to 100 frames (4.2 s): a blue blob flickers in at the very end |
| B4 `video/hd/5bt_bkB4_relaxed_sofa_snacks_..._cut_hd.mp4` | Seen from behind, an adult sitting up relaxed on a sofa holding a bowl of snacks, TV glow in front with only a soft green blur, a smartphone lying face-down on the coffee table (+ realism and safety words) | 22 | Fair: man in a green sweater seen from behind, relaxed, TV with green glow, snacks on the table. He sits on a low table in front of the sofa, and no phone lies face-down. Cut to 70 frames (2.9 s): after that he lifts a phone with something on its screen |
| B3 `video/hd/5bt_bkB3_thumb_tap_glow_..._cut_hd.mp4` | Extreme close-up in a dark room: an adult thumb touching the glass of a smartphone held in the other hand; the whole screen is completely blank, one even soft white-blue glow, no icons, no numbers (+ realism and safety words; still remade once, first stills showed fake text) | 66 | Good: the thumb taps a blank glowing screen. Cut to 80 frames (3.3 s): later, fake letters appear at the bottom of the screen |

## Voice: VoxCPM2 (Apache 2.0), `voice/`

An invented voice (no real person), the same presenter voice as the Sunday Thai clip: "An energetic young male sports presenter, excited confident announcer voice, Thai speaker", started from that clip's line L6. Five takes per line (seeds 11, 22, 33, 44, 55); the take that fits the order's length and reads back best with Whisper large-v3-turbo is kept. No take needed speeding up. All six lines are heard as written (similarity 0.95 to 1.00; the small differences are spelling only).

| File | Line | Seed | Length | Whisper heard | Similarity |
|---|---|---|---|---|---|
| `voice/L1.wav` | เคยลืมเวลาบอลเตะไหม | 22 | 1.49 s (max 2.5) | เคยลืมเวลาบอนเตะไหม | 0.95 |
| `voice/L2.wav` | กดติดตามทีมของคุณ แค่ครั้งเดียว | 11 | 2.47 s (max 3.0) | กดติดตามทีมของคุณแค่ครั้งเดียว | 1.00 |
| `voice/L3.wav` | ทุกนัดจะเข้าไปอยู่ในปฏิทินมือถือ | 11 | 2.40 s (max 3.0) | ทุกนัดจะเข้าไปอยู่ในปฏิทินมือถือ | 1.00 |
| `voice/L4.wav` | เวลาไทย พร้อมช่องถ่ายทอดสด | 11 | 1.87 s (max 2.5) | เวลาไทย พร้อมช่องถ่ายทอดสด | 1.00 |
| `voice/L5.wav` | ฟรี ไม่ต้องโหลดแอป | 11 | 1.28 s (max 2.0) | ฟรี ไม่ต้องโหลดแอป | 1.00 |
| `voice/L6.wav` | eventglobe.app ลิงก์อยู่ในโปรไฟล์ | 44 | 2.51 s (max 3.5) | Eventglobe.app ลิ้งอยู่ในโปรไฟล์ | 0.95 |

## Music: ACE-Step 1.5 (Apache 2.0), `music/`

30 s instrumental, 4 seeds made (101, 202, 303, 404). **Pick: `B_music_30s_seed202.wav`** (even level all through, about -15 LUFS). Spare: seed 303. Seed 404 left out (near-silent or too quiet). Lay it under the voice at about -14 dB.

Status: **all parts ready** (4 shots, 6 voice lines, music).
