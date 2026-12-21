"""Boxing Day, Premier League, where to watch in Thailand - Thai clip for TikTok @bangkok.101.

Shows the real EventGlobe Thai TV page (captures in shots/, taken 21 Dec 2026 from
https://eventglobe.app/watch/premier-league/th/th with club crests removed).
Every match, time and channel on screen is the page's own. Music is synthesised
(the CLI's make_music, no samples). Font: Kanit (SIL OFL 1.1).

  python3 make_boxing_th.py stills   -> a few full-size frames in out/
  python3 make_boxing_th.py          -> out/eventglobe-boxing-day-thai.mp4
"""
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT.parent / "2026-12-21"))  # the CLI's render.py (needs its fonts folder filled)
import render as cli  # noqa: E402  (the CLI's script: music only)

W, H, FPS = 1080, 1920, 30
BEAT = cli.BEAT  # 0.6 s
T_HOOK, T_ANSWER, T_LIST, T_END, T_TOTAL = 0.0, 4 * BEAT, 9 * BEAT, 21 * BEAT, 26 * BEAT

NAVY = (5, 7, 15)
NAVY2 = (11, 21, 48)
SKY = (125, 211, 252)
WHITE = (232, 236, 246)
GREY = (139, 150, 173)
RED = (239, 68, 68)
LINE = (28, 39, 64)


def font(weight, size):
    return ImageFont.truetype(str(ROOT / "fonts" / f"kanit-{weight}.ttf"), size, layout_engine=ImageFont.Layout.RAQM)


def ease(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def text_img(txt, weight, size, fill, glow=None, pad=40):
    f = font(weight, size)
    l, t, r, b = f.getbbox(txt)
    w, h = r - l + 2 * pad, b - t + 2 * pad
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if glow:
        g = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(g).text((pad - l, pad - t), txt, font=f, fill=glow + (190,))
        im = Image.alpha_composite(im, g.filter(ImageFilter.GaussianBlur(18)))
    ImageDraw.Draw(im).text((pad - l, pad - t), txt, font=f, fill=fill + (255,))
    return im


def pill_img(txt, weight, size, fg, bg, border=None, padx=36, pady=18):
    f = font(weight, size)
    l, t, r, b = f.getbbox(txt)
    asc, desc = f.getmetrics()
    w, h = r - l + 2 * padx, asc + desc + 2 * pady
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=bg + (255,), outline=(border + (255,)) if border else None, width=3)
    d.text((padx - l, pady), txt, font=f, fill=fg + (255,))
    return im


def put(frame, im, cx, y, alpha=1.0, scale=1.0):
    """Paste RGBA `im` centred on cx with its top at y."""
    if alpha <= 0.003:
        return
    if abs(scale - 1.0) > 1e-3:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    if alpha < 0.999:
        a = im.getchannel("A").point(lambda v: int(v * alpha))
        im = im.copy()
        im.putalpha(a)
    frame.alpha_composite(im, (int(cx - im.width / 2), int(y)))


# ----------------------------------------------------------------------------- backdrop
def make_bg():
    grad = np.linspace(0, 1, H)[:, None, None]
    top, bot = np.array(NAVY, float), np.array(NAVY2, float)
    arr = np.broadcast_to(top + (bot - top) * grad, (H, W, 3)).copy()
    yy, xx = np.mgrid[0:H, 0:W]
    glow = np.exp(-(((xx - 540) / 620) ** 2 + ((yy - 1250) / 760) ** 2))
    arr += glow[..., None] * np.array([10, 26, 60])
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")


def globe(t, cx, cy, r, strength=1.0):
    """EventGlobe's own mark, turning: a wire globe with one red dot."""
    s = 2
    im = Image.new("RGBA", (int(2 * r + 80) * s, int(2 * r + 80) * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = im.width / 2
    R = r * s
    a = int(70 * strength)
    d.ellipse((c - R, c - R, c + R, c + R), outline=SKY + (int(120 * strength),), width=3 * s)
    for k in range(6):
        ang = t * 0.5 + k * math.pi / 6
        wx = abs(math.cos(ang)) * R
        if wx > 4:
            d.ellipse((c - wx, c - R, c + wx, c + R), outline=SKY + (a,), width=2 * s)
    for lat in (-0.6, -0.3, 0.0, 0.3, 0.6):
        y = c + lat * R
        half = math.sqrt(1 - lat * lat) * R
        d.arc((c - half, y - half * 0.16, c + half, y + half * 0.16), 0, 180, fill=SKY + (a,), width=2 * s)
    ang = t * 0.9
    px, py = c + math.cos(ang) * R * 0.55, c - R * 0.35 + math.sin(ang) * R * 0.1
    if math.sin(ang + 0.6) > -0.6:
        rr = 15 * s
        d.ellipse((px - rr * 2.4, py - rr * 2.4, px + rr * 2.4, py + rr * 2.4), fill=RED + (int(50 * strength),))
        d.ellipse((px - rr, py - rr, px + rr, py + rr), fill=RED + (int(255 * strength),))
    im = im.resize((im.width // s, im.height // s), Image.LANCZOS)
    return im, int(cx - im.width / 2), int(cy - im.height / 2)


# ----------------------------------------------------------------------------- the real page
def browser_card(content, bar_text="eventglobe.app"):
    """Rounded window with a plain address bar around a capture of the live page."""
    bar = 92
    w, h = content.width, content.height + bar
    card = Image.new("RGBA", (w, h), NAVY + (255,))
    d = ImageDraw.Draw(card)
    d.rectangle((0, 0, w, bar), fill=(12, 18, 34, 255))
    for i, col in enumerate(((60, 72, 100), (60, 72, 100), (60, 72, 100))):
        d.ellipse((34 + i * 34, 36, 54 + i * 34, 56), fill=col + (255,))
    f = font(500, 34)
    tw = f.getlength(bar_text)
    d.rounded_rectangle((w / 2 - tw / 2 - 40, 20, w / 2 + tw / 2 + 40, 72), radius=26, fill=(5, 7, 15, 255))
    d.text((w / 2 - tw / 2, 24), bar_text, font=f, fill=GREY + (255,))
    card.paste(content.convert("RGBA"), (0, bar))
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=34, fill=255)
    card.putalpha(mask)
    edge = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(edge).rounded_rectangle((1, 1, w - 2, h - 2), radius=34, outline=(40, 58, 96, 255), width=3)
    return Image.alpha_composite(card, edge)


def sharpen(im):
    return im.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2))


def load_header():
    src = Image.open(ROOT / "shots" / "header.jpg").convert("RGB")
    return src.crop((30, 136, 1010, 336))  # the page title and its Monomax pill


def load_list():
    parts = [("s1407", 0, 560), ("s1967", 0, 560), ("s2527", 0, 426)]
    rows = [Image.open(ROOT / "shots" / f"{n}.jpg").convert("RGB").crop((0, a, 1345, b)) for n, a, b in parts]
    tall = Image.new("RGB", (1345, sum(r.height for r in rows)), NAVY)
    y = 0
    for r in rows:
        tall.paste(r, (0, y))
        y += r.height
    strip = tall.crop((40, 0, 840, tall.height))  # time + match + venue; the channel is named on screen
    sc = 1000 / strip.width
    return sharpen(strip.resize((1000, int(strip.height * sc)), Image.LANCZOS))


# ----------------------------------------------------------------------------- frames
class Clip:
    def __init__(self):
        self.bg = make_bg()
        self.header = load_header()
        self.list = load_list()
        self.vh = 1120  # list window height
        T = text_img
        self.t = {
            "tag": pill_img("พรีเมียร์ลีก · 26 ธ.ค.", 500, 46, SKY, (12, 22, 44), border=(40, 58, 96)),
            "h1": T("บ็อกซิ่งเดย์นี้", 800, 158, WHITE, glow=(40, 90, 200)),
            "h2": T("ดูบอลช่องไหน?", 800, 158, SKY, glow=(30, 110, 200)),
            "sub": T("7 คู่ · เวลาประเทศไทย", 500, 62, GREY),
            "ans1": T("เช็กได้ที่", 700, 84, WHITE),
            "ans2": T("EventGlobe", 800, 168, SKY, glow=(30, 110, 200)),
            "ans3": T("โปรแกรม + ช่องถ่ายทอดสด ในหน้าเดียว", 500, 50, GREY),
            "bar1": T("บ็อกซิ่งเดย์ · 7 คู่", 800, 80, WHITE),
            "bar2": pill_img("เวลาประเทศไทย · eventglobe.app", 700, 50, NAVY, SKY),
            "bar3": T("เวลาประเทศไทย", 500, 44, GREY),
            "end1": T("โปรแกรม + ช่องถ่ายทอดสด", 700, 76, WHITE),
            "end2": T("กีฬาและอีเวนต์ทั่วโลก", 500, 60, SKY),
            "url": T("eventglobe.app", 800, 138, WHITE, glow=(40, 110, 220), pad=60),
            "note": T("ช่องของแต่ละนัดอาจแตกต่างกัน", 500, 40, GREY),
        }

    def frame(self, t):
        f = self.bg.copy()
        if t < T_ANSWER:
            self.hook(f, t)
        elif t < T_LIST:
            self.answer(f, t - T_ANSWER)
        elif t < T_END:
            self.listing(f, t - T_LIST)
        else:
            self.end(f, t - T_END)
        # a short flash on every cut
        for cut in (T_ANSWER, T_LIST, T_END):
            dt = t - cut
            if 0 <= dt < 0.2:
                f.alpha_composite(Image.new("RGBA", (W, H), (125, 211, 252, int(70 * (1 - dt / 0.2)))))
        return f.convert("RGB")

    def hook(self, f, t):
        g, gx, gy = globe(t, 540, 1330, 360, strength=ease(t / 0.6))
        f.alpha_composite(g, (gx, gy))
        a = ease(t / 0.25)
        put(f, self.t["tag"], 540, 330 - 30 * (1 - a), a)
        a = ease(t / 0.3)
        put(f, self.t["h1"], 540, 440 + 60 * (1 - a), a, 1.12 - 0.12 * a)
        a = ease((t - 0.5) / 0.3)
        put(f, self.t["h2"], 540, 640 + 60 * (1 - a), a, 1.12 - 0.12 * a)
        a = ease((t - 1.1) / 0.4)
        put(f, self.t["sub"], 540, 900, a)

    def answer(self, f, t):
        g, gx, gy = globe(t + 1.5, 540, 1420, 300, strength=0.8)
        f.alpha_composite(g, (gx, gy))
        a = ease(t / 0.3)
        put(f, self.t["ans1"], 540, 300 + 40 * (1 - a), a)
        a = ease((t - 0.25) / 0.3)
        put(f, self.t["ans2"], 540, 400, a, 1.25 - 0.25 * a)
        a = ease((t - 0.9) / 0.4)
        put(f, self.t["ans3"], 540, 690, a)
        # the real page header, pushing in towards the channel pill
        z = 1.0 + 0.10 * ease(t / 3.0)
        hw, hh = self.header.size
        fx, fy = 0.30, 0.50  # centre of the page title
        cw, ch = hw / z, hh / z
        x0 = min(max(fx * hw - cw / 2, 0), hw - cw)
        y0 = min(max(fy * hh - ch / 2, 0), hh - ch)
        view = self.header.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((1000, int(1000 * hh / hw)), Image.LANCZOS)
        card = browser_card(sharpen(view))
        a = ease((t - 0.5) / 0.5)
        put(f, card, 540, 860 + 220 * (1 - a), a)

    def listing(self, f, t):
        dur = T_END - T_LIST
        a = ease(t / 0.3)
        put(f, self.t["bar1"], 540, 150 - 30 * (1 - a), a)
        scroll_max = self.list.height - self.vh
        p = ease(min(1.0, max(0.0, (t - 0.9) / (dur - 2.0))) ** 0.9) if t > 0.9 else 0.0
        # ease in and out so each card can be read
        q = min(1.0, max(0.0, (t - 0.9) / (dur - 2.0)))
        p = q * q * (3 - 2 * q)
        y0 = int(scroll_max * p)
        view = self.list.crop((0, y0, 1000, y0 + self.vh))
        card = browser_card(view)
        a = ease(t / 0.4)
        put(f, card, 540, 300 + 160 * (1 - a), a)
        a = ease((t - 0.5) / 0.4)
        put(f, self.t["bar2"], 540, 1540 + 30 * (1 - a), a)

    def end(self, f, t):
        g, gx, gy = globe(t + 3, 540, 1380, 330)
        f.alpha_composite(g, (gx, gy))
        a = ease(t / 0.3)
        put(f, self.t["end1"], 540, 360 + 40 * (1 - a), a)
        a = ease((t - 0.2) / 0.3)
        put(f, self.t["end2"], 540, 480, a)
        a = ease((t - 0.45) / 0.35)
        pulse = 1.0 + 0.02 * math.sin(t * 2 * math.pi / BEAT)
        put(f, self.t["url"], 540, 640, a, (1.18 - 0.18 * a) * pulse)
        a = ease((t - 1.0) / 0.4)
        put(f, self.t["note"], 540, 930, a)


def main():
    clip = Clip()
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for name, t in (("hook", 1.9), ("answer", T_ANSWER + 2.4), ("list_a", T_LIST + 1.2), ("list_b", T_LIST + 4.0),
                        ("list_c", T_END - 0.3), ("end", T_END + 2.2)):
            clip.frame(t).save(OUT / f"still_{name}.png")
        print("stills written; list height", clip.list.height)
        return
    name = "eventglobe-boxing-day-thai"
    audio = cli.make_music(T_TOTAL, 1, [T_HOOK, T_ANSWER, T_LIST, T_END], url_t=T_END, seed=44)
    wav = OUT / f"{name}.wav"
    cli.write_wav(wav, audio)
    tmp = OUT / f"{name}.tmp.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", str(wav), "-c:v", "libx264", "-preset", "slow", "-crf", "21", "-maxrate", "1700k",
                           "-bufsize", "3400k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-shortest",
                           "-movflags", "+faststart", str(tmp)], stdin=subprocess.PIPE)
    n = int(round(T_TOTAL * FPS))
    for i in range(n):
        ff.stdin.write(clip.frame(i / FPS).tobytes())
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("ffmpeg failed")
    tmp.rename(OUT / f"{name}.mp4")
    clip.frame(T_LIST + 4.0).save(OUT / f"{name}.png")
    print(name, round((OUT / f"{name}.mp4").stat().st_size / 1e6, 2), "MB")


if __name__ == "__main__":
    main()
