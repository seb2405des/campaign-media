# CATS PREMIER, episode 1: Arsenal v Brentford

For Quality Control (the grading chat), who passes it to the video desk. Written Fri 1 Jan 2027, about 14:10 Bangkok, by three cat agents (one per club and the presenter) and a supervisor.

**Seb's exact words, 13:36 to 13:52:** "they are both design as cat (designed like the style of south park character) both of them talk back to each other like in a podcast about a premier league game which is going to be played , like a pre game show" / "those 2 cats are funny and most of all sarcastic" / "the cats must have a funny voice and move like in south park" / "of course all the facts they use to mock and diminish the other team are somehow close to the reality" / "the overall ambiance must be humour , mockery , sarcasms" / "cats premier" / "add a 3rd cat agent which is the middle presenter , asking quest to the 2 others... they could be on a tv show" / "like the show called "in the mixer" with thierry henry".

**Game:** Tue 5 Jan, 19:30 London, Wed 6 Jan 02:30 Bangkok. First pick "start making now" in the big-games report.
**Story in one sentence:** a posh champion cat and a street cat insult each other's club on live TV while the street cat quietly pushes her CHAMPIONS mug off the desk. An Arsenal fan sends it to the one Brentford fan he knows, and back.
**Where:** English, YouTube Sport 101. TikTok in English too if there is room. Thai only after this one works.
**When:** Mon 4 Jan, evening Bangkok (at least 24 hours before). Ready for the Mon 11:15 look.

## The three cats (our own design, no existing character)
| Cat | Look | Funny voice |
|---|---|---|
| **SMUGSY**, Arsenal, she | White, red scarf, pearl earrings, half-shut eyes | Silly duchess: high, nasal, stretched, a tiny "mrrEEP!" when an insult lands |
| **BINS**, Brentford, he | Scruffy grey, bent ear, yellow-black scarf. Found in a bin, proud of it | Fast, hoarse, scratchy London street cat |
| **FLUFFY**, presenter, he | Completely bald, bow tie, bad wig. Nobody mentions it | Very deep, slow, bored, like a lift announcing floors |

## The script (34 s)
| # | From | Cat | Voice | Seen | Card at the top |
|---|---|---|---|---|---|
| 1 | 0.05 | SMUGSY | Brentford have brought bees to a cat fight. | Close on her, a paper bee jerks past her nose | CATS PREMIER, Arsenal v Brentford, Tuesday |
| 2 | 2.0 | FLUFFY | Bins. Any last words? | Close, dead stare | |
| 3 | 3.5 | BINS | Yeah. We held you one-one last month. | Long paw crosses Fluffy, pushes the mug: notch 1 | BRENTFORD 1-1 ARSENAL, 2 December |
| 4 | 5.7 | SMUGSY | People hold me too. Then they bleed. | Very close on "bleed", claws pop out. Wig jumps | |
| 5 | 7.8 | FLUFFY | Smugsy. Describe Brentford in one word. | Question card | |
| 6 | 10.7 | SMUGSY | Lunch. | Very close, then wide, everybody frozen half a second | |
| 7 | 11.7 | FLUFFY | Bins. Arsenal. One word. | Head turns | |
| 8 | 13.7 | BINS | Gunners. Who lost a shootout. | Mug: notch 2. Freeze. Wig jumps | CHAMPIONS LEAGUE FINAL 2026, Arsenal lost on penalties |
| 9 | 15.9 | FLUFFY | That's five. | Card with a big 5 | |
| 10 | 16.8 | SMUGSY | (mrrEEP!) Champions League final, darling. You watched from a bin. | Eyes snap wide, then half shut | |
| 11 | 19.9 | BINS | This bin won four-nil at Manchester United! | Bin lid lands on his head. Notch 3 | MAN UNITED 0-4 BRENTFORD, 28 November |
| 12 | 23.0 | FLUFFY | Why will you win Tuesday? | Wide | |
| 13 | 24.5 | SMUGSY | Six visits to the Emirates. No wins. Even mice learn. | Does not see her mug sliding | BRENTFORD AT THE EMIRATES, 6 visits, 0 wins |
| 14 | 28.0 | BINS | Took me seven tries to kill your sofa. Tuesday? Number seven! | Dead sofa pops up. Mug half off the desk | TUESDAY = VISIT No. 7, 19:30 London |
| 15 | 31.7 | FLUFFY | Champions, or insects? | Mug falls, SMASH, wig flies off, "mrrEEP!" | ARSENAL OR BRENTFORD? then eventglobe.app |

## The moving model
`cats-premier-model.mp4` (34.8 s, 1080x1920) is a working model with all three voices, so nobody has to guess. Everything is code, free: `source/show.html` draws the cats as flat paper pieces at 12 pictures a second (hops, tilts, head bobs, mouths that swap, hard freezes), `source/voice3.py` makes the voices, `source/render.py` makes the pictures. **Do not use the video model for this one:** it makes soft, real-looking movement; this must stay paper.

**What the desk still has to do:**
1. **Music:** none in the model. A cheeky live TV studio band, double bass, brush drums, muted trumpet, about 110 beats, stops dead for every freeze, one sting under the smash, 14 dB under the voices. Not childish.
2. **Studio audience:** short real-sounding laughs, one big "ooooh" after "bleed" and after "shootout". Never over a word.
3. **Voices:** these are free test voices. If the desk's tool can act better, make them again: same words, same characters, funnier. Invented voices, never an imitation of an existing cartoon or a real person. Weakest in the read-back: "Bins" (2), "This bin won" (11), "Took me" (14).
4. More paper tricks are welcome; the words stay.

## Facts, read Fri 1 Jan 2027. None can change on Saturday 2 January
| Line | Fact | Source |
|---|---|---|
| 1 | Brentford's nickname is the Bees | common knowledge |
| 3 | Brentford 1-1 Arsenal, 2 Dec 2026 | sports data feed |
| 8, 10 | Arsenal lost the 2026 Champions League final to PSG, 1-1, 4-3 on penalties, Budapest, 30 May | NBC, TSN, Euronews |
| 11 | Man United 0-4 Brentford, 28 Nov 2026 | premierleague.com, Al Jazeera |
| 13, 14 | Brentford at the Emirates: lost Sept 2018 (cup), Feb 2022, March 2024, Dec 2025; drew Feb 2023, April 2025. So Tuesday is visit 7 | 11v11, FBref, FootyPulse |
| 15 | Arsenal are champions of 2025-26 | Wikipedia, season page; Euronews |
"Last month" is right until 31 January. The rest is jokes. Nobody real is named, no badge, no kit, no betting.

## Two lines of THE STANDARDS this film breaks on purpose
- "A real moving picture": Seb asked for cartoon cats himself.
- "12 to 25 s for sport": three cats and fifteen turns need about 34 s. If it must be shorter, cut 5, 6, 7 and 9 together and make line 8 "You're called the Gunners. You lost a shootout." (about 27 s).

## Title and caption, proposal for Agent 2
Title: "Brentford brought bees to a cat fight | Arsenal v Brentford". Caption: "Arsenal v Brentford, Tuesday 19:30 UK. Smugsy says champions, Bins says insects. Who are you with? Voices and drawings made with AI and code." Hashtags: Agent 2 researches them as always.

## Next episodes
Same studio, new guests: every club gets its own cat. Ready questions: "Say something nice. Anything." / "Would you swap teams for tuna?" / "Who disappoints their owner more?"
