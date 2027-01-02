# Singapore Stone v4 pictures (#2543 point 3): (c) 1863 map zoom to the river mouth, (a) one clean Fig. 2 piece with the word circled, (f) Calcutta 1906.
import subprocess, math
from PIL import Image, ImageDraw, ImageFilter
W, H, FPS = 1080, 1920, 30
PAPER = (236, 228, 204)
PL = "../../../304908462082/scratchpad/free-video-tools/handover/singapore-stone/laidlay_1848_plate_full.jpg"
OUT = "//wsl.localhost/Ubuntu-24.04/home/lab/free-tools-test/en_films/singapore3/img/"
ease = lambda x: 0.5 - 0.5 * math.cos(math.pi * min(1, max(0, x)))


def movie(name, dur, draw):
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", OUT + name], stdin=subprocess.PIPE)
    n = int(round(dur * FPS))
    for i in range(n): ff.stdin.write(draw(i / FPS, dur).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); print("OK", name)


def view(src, cx, cy, side_w, box_w, box_h):
    """crop of src around (cx,cy), side_w source pixels wide, scaled to box_w x box_h"""
    sh = side_w * box_h / box_w
    x0, y0 = cx - side_w / 2, cy - sh / 2
    x0 = max(0, min(src.width - side_w, x0)); y0 = max(0, min(src.height - sh, y0))
    return src.resize((box_w, box_h), Image.LANCZOS, box=(x0, y0, x0 + side_w, y0 + sh)), (x0, y0, side_w / box_w)


# (c) 1863 map: square window, push from the harbour to the river mouth (Battery Fullerton at 1230,578 in the 2100x850 scan)
MAP = Image.open("../pics_dl/singapore_old/fort.jpg").convert("RGB")
FX, FY = 1232, 583
def dmap(t, d):
    k = ease(t / (d * 0.8)); side = 850 - (850 - 430) * k
    im, (x0, y0, s) = view(MAP, FX, FY - 40 * k, side, 1080, 1080)
    bg = Image.new("RGB", (W, H), PAPER); bg.paste(im, (0, 520)); dr = ImageDraw.Draw(bg)
    px, py = (FX - x0) / s, (FY - y0) / s + 520
    r = 46 + 10 * math.sin(t * 9)
    for w_, c in ((16, (255, 255, 255)), (9, (225, 30, 30))):
        dr.ellipse([px - r, py - r, px + r, py + r], outline=c, width=w_)
    return bg
#movie("map1863.mp4", 1.8, dmap)

# (a) Fig. 2 alone, full width on paper; the word bharala at (1910,1993) 648x176; slow push toward it; red circle from 5.16 s
PLI = Image.open(PL).convert("RGB")
F2 = (560, 1380, 2960, 2880)       # Fig. 2 with its outline
WX, WY, WW, WH = 1910, 1993, 648, 176
def ddraw(t, d):
    k = 0.35 * ease(t / d); cw = (F2[2] - F2[0]) * (1 - 0.30 * k)
    cx = (F2[0] + F2[2]) / 2 * (1 - k) + (WX + WW / 2) * k; cy = (F2[1] + F2[3]) / 2 * (1 - k) + (WY + WH / 2) * k
    bh = int(1080 * (F2[3] - F2[1]) / (F2[2] - F2[0]))
    im, (x0, y0, s) = view(PLI, cx, cy, cw, 1080, bh)
    bg = Image.new("RGB", (W, H), PAPER); top = 600; bg.paste(im, (0, top)); dr = ImageDraw.Draw(bg)
    if t >= 5.16:
        a = min(1, (t - 5.16) / 0.25)
        ex0, ey0 = (WX - 40 - x0) / s, (WY - 50 - y0) / s + top; ex1, ey1 = (WX + WW + 40 - x0) / s, (WY + WH + 50 - y0) / s + top
        cxm, cym = (ex0 + ex1) / 2, (ey0 + ey1) / 2; rx, ry = (ex1 - ex0) / 2 * (0.6 + 0.4 * a), (ey1 - ey0) / 2 * (0.6 + 0.4 * a)
        dr.ellipse([cxm - rx, cym - ry, cxm + rx, cym + ry], outline=(225, 30, 30), width=12)
    return bg
movie("draw1848.mp4", 6.49, ddraw)

# (f) Calcutta: the Indian Museum, 1906 photo (public domain), slow push
KOL = Image.open("../pics_dl/singapore_old/kolkata.jpg").convert("RGB").crop((0, 0, 2239, 1440))
def dkol(t, d):
    k = ease(t / d)
    im, _ = view(KOL, 900, 720, 810 - 110 * k, 1080, 1920)
    return im
#movie("calcutta1906.mp4", 1.5, dkol)
