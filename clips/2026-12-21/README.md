# Clips, 21 Dec 2026

Three vertical promo clips: 1080 x 1920, 30 fps, H.264 + AAC, MP4, each under 3.5 MB. Every picture, motion and sound in them was made by code (`render.py` in this folder). No image, video or music model was used, and nothing was copied: no photos, footage, logos, crests or TV graphics. No real or generated people appear.

| File | For | Length |
|---|---|---|
| `eventglobe-boxing-day-th.mp4` | TikTok @bangkok.101 | 15.0 s |
| `sgtennishub-find-a-court.mp4` | Instagram @sgtennishub + YouTube Sport 101 | 14.4 s |
| `builtformatch-free-for-players.mp4` | Instagram @builtformatch + YouTube Sport 101 | 14.4 s |

Each clip has a still PNG (same name), taken from its busiest moment. Each clip ends on the site address, large, for 3.6 s or more.

## Facts shown and where they came from

All times below are when the page was read, in Bangkok time.

### eventglobe-boxing-day-th.mp4

Source: https://eventglobe.app/watch/in/th, read 21 Dec 2026 05:14 (Bangkok). The page gives times in Thailand time. The clip shows every Premier League match the page listed for Saturday 26 December, plus the two in the early hours of Sunday 27 December (Thailand time), with the broadcaster exactly as the page shows it:

- Sat 26 Dec 19:30: Leeds United at Aston Villa (Monomax)
- Sat 26 Dec 22:00: AFC Bournemouth at Tottenham Hotspur; Brentford at Ipswich Town; Brighton & Hove Albion at Fulham; Sunderland at Everton (all Monomax)
- Sun 27 Dec 00:30: Liverpool at Hull City (Monomax)
- Sun 27 Dec 03:00: Manchester City at Newcastle United (Monomax)

The page also says: "The table names the broadcaster that holds the rights in each country; the channel of a single match can differ." The clip carries that warning in small type ("Listed rights holder in Thailand. A single match's channel can differ.").

The clip contains no betting words, odds or rankings.

### sgtennishub-find-a-court.mp4

Source: https://sgtennishub.com, read 21 Dec 2026 05:14 (Bangkok). The page says SGTennisHub is "a free site for adults who play tennis in Singapore". Its listed actions are "Say which courts you will be at and when, see who else will be there, and message them", and its title is "Tennis courts, partners and coaches in Singapore".

The clip says: find a court and someone to play with, in Singapore; say which courts you'll be at and when; see who else will be there; message them; free, for adults who play tennis; courts, partners, coaches; sgtennishub.com. It gives no count of players or coaches.

### builtformatch-free-for-players.mp4

Source: https://builtformatch.com, the live app's English text, read 21 Dec 2026 05:16 (Bangkok). The page is a single-page app; its text was read from the live script bundle. It shows:

- the home title "Find tennis people wherever the tour takes you"
- "Find players, coaches, and hitting partners while you travel."
- "Form pods for shared travel and training."
- the sign-in line "find your hitting partner. Your doubles partner. A coach, a physio, someone to share the coach with. — one map, your city, your tournament, your dates."

The clip says: wherever the tour takes you; find your hitting partner; your doubles partner; a coach, a physio; someone to share the coach with; one map, your city, your tournament, your dates; free, for players and coaches on tour; builtformatch.com.

**Changed 21 Dec 2026, 14:45 (Bangkok), by the chat.** The first render had a screen "FORM PODS for shared travel and training". Pods were removed from the product (ADR 0007); that line was an old string still in the app's text. The clip was rendered again from `render.py` with that screen replaced by "FREE, for players and coaches on tour". The live home page now reads "BuiltForMatch is a free tool for competitive tennis players, coaches and service providers who travel to tournaments" (read 21 Dec 2026 11:10, Bangkok), so "free" is now a fact from the site. Everything else is unchanged.

## How they were made

- **Picture and motion:** Python 3.14 with Pillow 12.2 (HPND licence) and NumPy 2.4 (BSD). The script draws a sunset sky, a sun, a city skyline, glow, haze, a moving light leak, light film grain and a neon perspective floor (a grid for the football clip, a tennis court for the two tennis clips). Text slides and pushes in on the beat with motion ghosts, the camera punches in on every cut, and nothing stays still for more than about 1.2 s.
- **Encoding:** FFmpeg 8.1.1 (LGPL/GPL build), libx264 two-pass at 1500 kb/s, AAC at 128 kb/s.
- **Music:** synthesised note by note in NumPy by the same script. There is no model, sample or recording, so nothing is licensed from anyone else, and it has no vocals. In words, the music is: an instrumental, laid-back 100 BPM beat in a minor key (i–VI–III–VII); a heavy sub bass with octave pops, pumped by the kick; deep kick, clap on 2 and 4, swung hi-hats; warm detuned pad chords; a bright plucked arpeggio in the second half; and a noise riser into a low boom on the final card. The clips use different keys (F, G, E).
- **Fonts:** Archivo 700 (headlines, narrowed to 80% width in rendering) and Archivo variable (small text), plus Instrument Serif (accent lines). All are under the SIL Open Font License 1.1, from `seb2405des/campaign-maker` `maker/fonts`. The licence files are in `fonts/`.

Built on Seb's laptop on 21 Dec 2026. No account was used or touched to make them.
