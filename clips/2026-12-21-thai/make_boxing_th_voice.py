"""Voiced version of the Thai Boxing Day clip: the part after the mascot's opening shot.

The mascot's voice (vidIQ voice "Tonce") reads the schedule; the row being read is
highlighted on the real EventGlobe page and the page scrolls to it. Timings come from
the voiceover's own line starts (seconds, measured from the start of the whole video).

  python3 make_boxing_th_voice.py stills
  python3 make_boxing_th_voice.py          -> out/eventglobe-boxing-day-thai-voiced-part.mp4 (no sound)
"""
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

import make_boxing_th as base
from make_boxing_th import BEAT, FPS, H, OUT, SKY, W, browser_card, ease, globe, put  # noqa: F401

VOICE_AT = 0.3            # the voiceover starts this long after the video starts
SCENE1 = 4.5              # length of the mascot's opening shot
LINE_STARTS = [0.0, 4.205714, 7.444898, 11.075918, 15.36, 17.71102, 20.48, 22.517551, 26.723265, 30.589388]
VOICE_END = 34.45551
# local time (this clip starts when the mascot shot ends)
LOCAL = [VOICE_AT + s - SCENE1 for s in LINE_STARTS]
T_END = LOCAL[9]
T_TOTAL = VOICE_AT + VOICE_END - SCENE1 + 1.3
# which row of the page each spoken line reads (None = the date line)
ROW_OF_LINE = {1: None, 2: 0, 3: 1, 4: 2, 5: 3, 6: 4, 7: 5, 8: 6}


def find_rows(strip):
    """Top and bottom of every match card in the page strip, found from the card's own background."""
    col = np.asarray(strip.convert("RGB"))[:, 28:60, :].astype(int).mean(axis=1)
    inside = (col[:, 2] > 24) & (col[:, 2] < 60)  # card fill is a touch lighter than the page
    rows, start = [], None
    for y, v in enumerate(inside):
        if v and start is None:
            start = y
        elif not v and start is not None:
            if y - start > 120:
                rows.append((start, y))
            start = None
    if start is not None and len(inside) - start > 120:
        rows.append((start, len(inside)))
    # the time label makes the upper part of a card read darker in these columns: every card is 234 px tall
    return [(b - 234, b) for _, b in rows]


class Voiced(base.Clip):
    def __init__(self):
        super().__init__()
        self.rows = find_rows(self.list)
        self.scroll_max = self.list.height - self.vh
        self.targets = {}
        for line, row in ROW_OF_LINE.items():
            if row is None:
                self.targets[line] = 0
            else:
                a, b = self.rows[row]
                self.targets[line] = int(min(max((a + b) / 2 - self.vh * 0.42, 0), self.scroll_max))

    def current_line(self, t):
        cur = 1
        for i in range(1, 9):
            if t >= LOCAL[i] - 0.05:
                cur = i
        return cur

    def scroll_at(self, t):
        cur = self.current_line(t)
        prev = self.targets[cur - 1] if cur > 1 else 0
        k = ease((t - (LOCAL[cur] - 0.05)) / 0.6)
        return prev + (self.targets[cur] - prev) * k

    def frame(self, t):
        f = self.bg.copy()
        if t < T_END:
            self.listing(f, t)
        else:
            self.end(f, t - T_END)
        if 0 <= t - T_END < 0.2:
            f.alpha_composite(Image.new("RGBA", (W, H), (125, 211, 252, int(70 * (1 - (t - T_END) / 0.2)))))
        return f.convert("RGB")

    def listing(self, f, t):
        a = ease(t / 0.3)
        put(f, self.t["bar1"], 540, 150 - 30 * (1 - a), a)
        y0 = int(self.scroll_at(t))
        view = self.list.crop((0, y0, 1000, y0 + self.vh)).convert("RGBA")
        cur = self.current_line(t)
        row = ROW_OF_LINE[cur]
        if row is not None:
            top, bot = self.rows[row]
            k = ease((t - LOCAL[cur]) / 0.25)
            hl = Image.new("RGBA", view.size, (0, 0, 0, 0))
            d = ImageDraw.Draw(hl)
            box = (6, top - y0 - 4, 994, bot - y0 + 4)
            d.rounded_rectangle(box, radius=26, fill=SKY + (int(34 * k),), outline=SKY + (int(255 * k),), width=6)
            view = Image.alpha_composite(view, hl)
        card = browser_card(view)
        a = ease(t / 0.4)
        put(f, card, 540, 300 + 160 * (1 - a), a)
        a = ease((t - 0.5) / 0.4)
        put(f, self.t["bar2"], 540, 1540 + 30 * (1 - a), a)


def main():
    clip = Voiced()
    print("rows", clip.rows, "targets", clip.targets, "total", round(T_TOTAL, 2), "end at", round(T_END, 2))
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for name, t in (("l1", LOCAL[1] + 1.5), ("l2", LOCAL[2] + 1.5), ("l4", LOCAL[4] + 1.2), ("l6", LOCAL[6] + 1.2),
                        ("l7", LOCAL[7] + 2.0), ("l8", LOCAL[8] + 2.0), ("end", T_END + 2.5)):
            clip.frame(t).save(OUT / f"vstill_{name}.png")
        return
    name = "eventglobe-boxing-day-thai-voiced-part"
    tmp = OUT / f"{name}.tmp.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "21", "-maxrate", "1500k", "-bufsize", "3000k",
                           "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(tmp)], stdin=subprocess.PIPE)
    for i in range(int(round(T_TOTAL * FPS))):
        ff.stdin.write(clip.frame(i / FPS).tobytes())
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("ffmpeg failed")
    tmp.rename(OUT / f"{name}.mp4")
    print(name, round((OUT / f"{name}.mp4").stat().st_size / 1e6, 2), "MB")


if __name__ == "__main__":
    main()
