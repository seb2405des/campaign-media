# LA VANILLE v3 (#2484): the riddle. What is under the silver dome? No name before bar 5.
# 8 bars of the house track (100 bpm, bar 2.4 s) = 19.2 s (the seven lines need 17 s of speech, 7 bars cannot hold them).
# python lv3_build.py OUT.mp4
import json, os, subprocess, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = sys.argv[1]
R = "C:/Users/sebde/Videos/la-vanille-rebuild"
B = R + "/brand/"; FILM = R + "/brand_film.mp4"; P = R + "/parts/clips/2026-12-29-la-vanille/"
CL = "C:/Users/sebde/OneDrive/Desktop/La Vanille/clips/"
WO = "//wsl.localhost/Ubuntu-24.04/home/lab/free-tools-test/wan14_out/"
VO = "//wsl.localhost/Ubuntu-24.04/home/lab/free-tools-test/agent1/lv2/v3_en_"
DOME = WO + "w14_lvd_hotel_dome_s4242_00001_.mp4"; PLANE = WO + "w14_lvp_plane_blind_s4242_00001_.mp4"
TMP = R + "/v3/tmp"; os.makedirs(TMP, exist_ok=True)
W, H, FPS, BAR, BEAT = 1080, 1920, 30, 2.4, 0.6
PINK = (225, 0, 87); WHITE = (255, 255, 255)
FB = "C:/Windows/Fonts/seguibl.ttf"; FS = "C:/Windows/Fonts/seguisb.ttf"
ENC = ["-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", str(FPS)]

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print("FFMPEG FAIL", " ".join(cmd)[:300], r.stderr[-1500:]); raise SystemExit(1)

def text_png(name, lines, y, size, color=WHITE, font=FB, track=2, edge=True, box=None):
    """thick white words with a soft dark edge, no grey box"""
    f = ImageFont.truetype(font, size); im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); yy = y
    for s in lines:
        wd = sum(d.textlength(c, font=f) for c in s) + track * (len(s) - 1); x = (W - wd) / 2
        bb = d.textbbox((0, 0), s, font=f)
        if box:
            d.rounded_rectangle([x - 22, yy - 10, x + wd + 22, yy + bb[3] - bb[1] + 22], 14, fill=box)
        for c in s:
            ds.text((x, yy - bb[1]), c, font=f, fill=(0, 0, 0, 210), stroke_width=max(2, size // 22), stroke_fill=(0, 0, 0, 210))
            x += d.textlength(c, font=f) + track
        x = (W - wd) / 2
        for c in s:
            d.text((x, yy - bb[1]), c, font=f, fill=color); x += d.textlength(c, font=f) + track
        yy += (bb[3] - bb[1]) + int(size * 0.22)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if edge: out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(max(4, size // 14))))
    out.alpha_composite(im); p = f"{TMP}/{name}.png"; out.save(p); return p

def clip(name, src, a, b, speed, vf, dur):
    p = f"{TMP}/{name}.mp4"
    run(["ffmpeg", "-y", "-ss", str(a), "-t", str(b - a), "-i", src, "-an", "-vf",
         f"{vf},setpts=PTS/{speed},fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration=2,trim=duration={dur}", *ENC, p])
    return p

def cat(name, parts, dur):
    lst = f"{TMP}/{name}.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    p = f"{TMP}/{name}.mp4"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-vf", f"tpad=stop_mode=clone:stop_duration=2,trim=duration={dur},setpts=PTS-STARTPTS", *ENC, p]); return p

def frames(name, dur, draw):
    p = f"{TMP}/{name}.mp4"; n = int(round(dur * FPS))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *ENC, p], stdin=subprocess.PIPE)
    for i in range(n): ff.stdin.write(draw(i, i / FPS).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); return p

_c = {}
def img(f, h):
    if (f, h) not in _c:
        im = Image.open(B + f).convert("RGBA"); _c[(f, h)] = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    return _c[(f, h)]
def paste(bg, im, cx, cy, s=1.0):
    if s != 1.0: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
    bg.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
ease = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
TUB = {"vanilla": "KFBoEfU2JgyIntrrD7vShI0deRk.png", "mango": "wY6mO9WkOSjHyX4zaQqkYJfGOU.png", "pistachio": "51HoMzHdtXtPQaR2eVt9J45eOs.png", "choc": "pZwweZNcNPEpFbTlLlbU96VQoM.png"}
SCOOP = {"vanilla": "XCgpx7r0Fl8N6CJcHgFUpgEY8.png", "mango": "U32ThaiPYmMnk986Mq36H6iOSsU.png", "pistachio": "I2gab8RxkQM8Z3OoYYoUmsjBE8.png", "choc": "4BPNVxPgHksnhoJak7ssc8Ak.png"}
COL = {"vanilla": (238, 232, 220), "mango": (247, 196, 0), "pistachio": (120, 150, 70), "choc": (110, 75, 45)}

segs = []
# bar 1, 0.0-2.4: AI hotel table, the gloved hand lifts the dome into a flash of light (nothing seen under it)
d1 = clip("s1", DOME, 0.4, 3.25, 2.85 / BAR, "null", BAR)
segs.append(d1)
# bar 2, 2.4-4.8: match cut, round dome -> round real mango ball, close, no tub label (label zone soft and under the words)
segs.append(cat("s2", [clip("s2a", FILM, 0.5, 1.2, 1.4, "crop=360:640:1100:0", 0.5),
                       clip("s2b", FILM, 1.2, 2.05, 0.45, "crop=360:640:1100:0", BAR - 0.5)], BAR))
# bar 3, 4.8-7.2: AI plane, the blind goes up, sunrise floods the seat
segs.append(clip("s3", PLANE, 1.0, 4.6, 1.5, "null", BAR))
# bar 4, 7.2-9.6: real scoop through vanilla, very close (their Facebook clip, lid and label out of frame)
segs.append(clip("s4", CL + "vanilla-scooping.mp4", 3.6, 7.0, 3.4 / BAR, "crop=608:1080:236:0", BAR))
# bar 5, 9.6-12.0: pink is never empty: the white tub is already falling at the first frame, lands on the half beat
tubv = img(TUB["vanilla"], 900)
def s5(i, t):
    bg = Image.new("RGBA", (W, H), PINK + (255,)); land = BEAT / 2
    if t < land: y = 300 + (1000 - 300) * (t / land) ** 2; sq = 1.0
    else: k = t - land; y = 1000 - 26 * math.exp(-9 * k) * abs(math.sin(k * 22)); sq = 1 - .05 * math.exp(-14 * k)
    s = 1 + .04 * max(0, t - land) / (BAR - land)
    im = tubv.resize((int(tubv.width * s), int(tubv.height * s * sq)), Image.BILINEAR); paste(bg, im, W / 2, y); return bg
segs.append(frames("s5", BAR, s5))
# bar 6, 12.0-14.4: four tubs, one per beat, the scoop sits on its tub
RUN = ["vanilla", "choc", "mango", "pistachio"]
def s6(i, t):
    j = min(3, int(t / BEAT)); k = RUN[j]; u = t - j * BEAT
    bg = Image.new("RGBA", (W, H), COL[k] + (255,)); e = ease(u / .2)
    paste(bg, img(TUB[k], 820), W / 2, 1240 + (1 - e) * 80)
    paste(bg, img(SCOOP[k], 640), W / 2, 760 - (1 - e) * 120, .92 + .08 * e); return bg
segs.append(frames("s6", BAR, s6))
# bar 7, 14.4-16.8: the real shop with customers from behind (1.2 s), then chocolate pouring from their machine (1.2 s)
segs.append(cat("s7", [clip("s7a", CL + "shop-front-and-counter.mp4", 48.1, 49.4, 1.3 / 1.2, "null", 1.2),
                       clip("s7b", CL + "chocolate-machine.mp4", 4.6, 7.0, 2.0, "null", 1.2)], BAR))
# bar 8, 16.8-19.2: the real mango scoop again, full, bright, with its label
segs.append(cat("s8", [clip("s8a", FILM, 0.0, 1.3, 1.6, "crop=608:1080:946:0", 1.3 / 1.6),
                       clip("s8b", FILM, 1.3, 2.05, 0.5, "crop=608:1080:946:0", BAR - 1.3 / 1.6)], BAR))
base = cat("base", segs, 8 * BAR)

# ---------- words ----------
OV = [(text_png("t1", ["STAYED AT A 5-STAR", "HOTEL IN BANGKOK?"], 290, 80), 0.0, 2.4),
      (text_png("ai1", ["AI picture"], 160, 44, font=FS, edge=False, box=(0, 0, 0, 150)), 0.0, 2.4),
      (text_png("t2", ["YOU MAY HAVE", "EATEN THIS"], 1380, 110), 2.55, 4.8),
      (text_png("t3", ["OR ON A PLANE"], 300, 104), 4.85, 7.2),
      (text_png("ai3", ["AI picture"], 160, 44, font=FS, edge=False, box=(0, 0, 0, 150)), 4.8, 7.2),
      (text_png("t4", ["YOU COULDN'T", "BUY IT"], 1380, 116), 8.7, 9.6),
      (text_png("t5", ["LA VANILLE"], 1500, 150), 11.2, 12.0),
      (text_png("t6", ["13 FLAVOURS"], 230, 110), 12.05, 13.3),
      (text_png("bkk", ["BANGKOK"], 230, 150), 13.3, 14.4),
      (text_png("hkt", ["PHUKET"], 230, 150), 14.33, 15.43),
      (text_png("grab", ["GRAB"], 230, 170), 15.43, 16.8),
      (text_png("t8", ["WHO ATE IT", "WITH YOU?"], 250, 118), 16.8, 19.2),
      (text_png("handle", ["@lavanille.icecream"], 1330, 60, font=FS), 17.3, 19.2),
      (text_png("credit", ["AI: hotel and plane pictures, voice, music.", "Ice cream and shop: La Vanille."], 1420, 34, font=FS, edge=False, box=(0, 0, 0, 140)), 17.3, 19.2)]

# white flash at the lift (2.15-2.4), fading out of white into the mango ball (2.4-2.55)
flash = f"{TMP}/flash.png"; Image.new("RGBA", (W, H), (255, 250, 238, 255)).save(flash)

# ---------- sound ----------
MU = P + "music/lv_house_20s_seed303.wav"; SN = P + "sounds/"
VOICE = [("L1_seed33", 0.05, 1.0), ("L2_seed44", 2.55, 1.0), ("L3_seed33", 4.85, 1.1), ("L4b_seed44", 7.75, 1.0),
         ("L5_seed44", 9.9, 1.0), ("L6_seed11", 12.05, 1.0), ("L7_seed44", 16.3, 1.0)]
inp = ["-i", MU]; fc = []; n = 1
fc.append(f"[0:a]atrim=start=0.033,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
          f"volume=enable='between(t,9.6,9.9)':volume=0,afade=t=out:st={8 * BAR - .6}:d=0.6,volume=0.40[mu]")
mix = ["[mu]"]
for f, at, g in [("lid_pop.wav", 2.1, .5), ("scoop_curl.wav", 2.6, .45), ("spoon_through_ice_cream.wav", 7.35, .5), ("tub_set_down.wav", 9.9, 1.0)]:
    inp += ["-i", SN + f]; fc.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g},adelay={int(at * 1000)}|{int(at * 1000)}[x{n}]"); mix.append(f"[x{n}]"); n += 1
for f, at, tempo in VOICE:
    inp += ["-i", VO + f + ".wav"]
    fc.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,atempo={tempo},adelay={int(at * 1000)}|{int(at * 1000)}[x{n}]"); mix.append(f"[x{n}]"); n += 1
fc.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0,apad,atrim=duration={8 * BAR}[pre]")
pre = f"{TMP}/pre.wav"
run(["ffmpeg", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[pre]", pre])
I = float([l for l in subprocess.run(["ffmpeg", "-hide_banner", "-i", pre, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.splitlines() if l.strip().startswith("I:")][-1].split()[1])
aud = f"{TMP}/aud.wav"
run(["ffmpeg", "-y", "-i", pre, "-af", f"volume={-14 - I:.2f}dB,alimiter=limit=0.85:level=false", aud])

inp2 = ["-i", base] + sum([["-i", p] for p, _, _ in OV], []) + ["-loop", "1", "-t", str(8 * BAR), "-i", flash, "-i", aud]
fi = len(OV) + 1
vf = f"[{fi}:v]format=rgba,fade=t=in:st=2.15:d=0.25:alpha=1,fade=t=out:st=2.4:d=0.15:alpha=1[fl];[0:v][fl]overlay=0:0[b0];[b0]"
# the mango label zone in bar 2 goes soft (y > 1410 of the 3x blow-up)
vf += f"split[m1][m2];[m2]crop={W}:510:0:1410,boxblur=28:2[mb];[m1][mb]overlay=0:1410:enable='between(t,2.4,4.8)'[b1];[b1]"
for k, (p, a, b) in enumerate(OV):
    vf += f"[{k + 1}:v]overlay=0:0:enable='between(t,{a},{b - .001})'"
    vf += f"[o{k}];[o{k}]" if k < len(OV) - 1 else "[vo]"
run(["ffmpeg", "-y", *inp2, "-filter_complex", vf, "-map", "[vo]", "-map", f"{fi + 1}:a", "-c:v", "libx264", "-crf", "17", "-preset", "slow",
     "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(8 * BAR), "-movflags", "+faststart", OUT])
print("OK", OUT, "loudness in", I)
