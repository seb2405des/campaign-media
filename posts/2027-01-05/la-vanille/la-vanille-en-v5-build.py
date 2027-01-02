# LA VANILLE v4 (#2506 point 3): the riddle. What is under the silver dome? No name before bar 5.
# 8 bars of the house track (100 bpm, bar 2.4 s) = 19.2 s (the seven lines need 17 s of speech, 7 bars cannot hold them).
# python lv3_build.py OUT.mp4
import json, os, subprocess, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = sys.argv[1]
R = "C:/Users/sebde/Videos/la-vanille-rebuild"
B = R + "/brand/"; FILM = R + "/brand_film.mp4"; P = R + "/parts/clips/2026-12-29-la-vanille/"
CL = "C:/Users/sebde/OneDrive/Desktop/La Vanille/clips/"
WO = "//wsl.localhost/Ubuntu-24.04/home/lab/free-tools-test/wan14_out/"
VO = "//wsl.localhost/Ubuntu-24.04/home/lab/free-tools-test/agent1/lv2/"
END = 19.2; T_LV = 12.0 + 1.32
DOME = WO + "w14_lvd_hotel_dome_s4242_00001_.mp4"; PLANE = WO + "w14_lvp_plane_blind_s4242_00001_.mp4"
TMP = R + "/v5/tmp"; os.makedirs(TMP, exist_ok=True)
W, H, FPS, BAR, BEAT = 1080, 1920, 30, 2.4, 0.6
PINK = (225, 0, 87); WHITE = (255, 255, 255)
FB = "C:/Windows/Fonts/seguibl.ttf"; FS = "C:/Windows/Fonts/seguisb.ttf"
ENC = ["-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", str(FPS)]

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print("FFMPEG FAIL", " ".join(cmd)[:300], r.stderr[-1500:]); raise SystemExit(1)

def text_png(name, lines, y, size, color=WHITE, font=FB, track=2, edge=True, box=None, strong=False):
    """thick white words with a soft dark edge, no grey box"""
    f = ImageFont.truetype(font, size); im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); yy = y
    for s in lines:
        wd = sum(d.textlength(c, font=f) for c in s) + track * (len(s) - 1); x = (W - wd) / 2
        bb = d.textbbox((0, 0), s, font=f)
        if box:
            d.rounded_rectangle([x - 22, yy - 16, x + wd + 22, yy + bb[3] - bb[1] + 16], 14, fill=box)
        for c in s:
            ds.text((x, yy - bb[1]), c, font=f, fill=(0, 0, 0, 210), stroke_width=max(2, size // 22), stroke_fill=(0, 0, 0, 210))
            x += d.textlength(c, font=f) + track
        x = (W - wd) / 2
        for c in s:
            d.text((x, yy - bb[1]), c, font=f, fill=color); x += d.textlength(c, font=f) + track
        yy += (bb[3] - bb[1]) + int(size * 0.22)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if edge: out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(max(4, size // 14))))
    if strong: out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(max(8, size // 7)))); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3)))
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
MCROP = "crop=360:640:1100:0"
# A 0.0-3.0: REAL mango scoop moving from the first frame, close, no label
segs.append(clip("sA", FILM, 0.5, 2.05, 1.55 / 3.0, MCROP, 3.0))
# B 3.0-4.2: REAL vanilla scoop
segs.append(clip("sB", CL + "vanilla-scooping.mp4", 3.6, 5.0, 1.4 / 1.2, "crop=608:1080:236:0", 1.2))
# C 4.2-7.8: AI dome (window cropped away), lift at once, flash at 5.4, then REAL chocolate ribbon
DC = "crop=iw*0.62:ih*0.62:iw*0.19:ih*0.38"
segs.append(cat("sC", [clip("sC1", DOME, 0.4, 3.25, 2.85 / 1.35, DC, 1.35),
                       clip("sC2", CL + "chocolate-machine.mp4", 3.2, 6.6, 3.4 / 2.25, "crop=iw*0.8:ih*0.8:0:ih*0.04", 2.25)], 3.6))
# D 7.8-10.2: AI plane 1 s, then the REAL ribbon again (later part)
segs.append(cat("sD", [clip("sD1", PLANE, 1.0, 2.5, 1.5, "null", 1.0),
                       clip("sD2", CL + "chocolate-machine.mp4", 6.6, 9.8, 3.2 / 1.4, "crop=iw*0.72:ih*0.72:iw*0.28:0", 1.4)], 2.4))
# E 10.2-12.0: REAL vanilla, another piece
segs.append(clip("sE", CL + "vanilla-scooping.mp4", 5.0, 7.0, 2.0 / 1.8, "crop=608:1080:236:0", 1.8))
# F 12.0-14.4: pink, white tub falls, lands on the half beat
tubv = img(TUB["vanilla"], 900)
def sF(i, t):
    bg = Image.new("RGBA", (W, H), PINK + (255,)); land = BEAT / 2
    if t < land: y = 300 + (1000 - 300) * (t / land) ** 2; sq = 1.0
    else: k = t - land; y = 1000 - 26 * math.exp(-9 * k) * abs(math.sin(k * 22)); sq = 1 - .05 * math.exp(-14 * k)
    s = 1 + .04 * max(0, t - land) / (BAR - land)
    im = tubv.resize((int(tubv.width * s), int(tubv.height * s * sq)), Image.BILINEAR); paste(bg, im, W / 2, y); return bg
segs.append(frames("sF", BAR, sF))
# G 14.4-15.6: REAL shop front, whole sign
segs.append(clip("sG", CL + "shop-front-and-counter.mp4", 1.25, 1.78, 0.53 / 1.2, "minterpolate=fps=60:mi_mode=blend", 1.2))
# H 15.6-19.2: REAL mango with its label, the scoop lifting all the time
segs.append(clip("sH", FILM, 0.0, 2.05, 2.05 / 3.6, "crop=608:1080:946:0", 3.6))
base = cat("base", segs, END)

# ---------- words ----------
AIB = dict(font=FS, edge=False, box=(0, 0, 0, 150))
OV = [(text_png("t1", ["BEST ICE CREAM", "IN BANGKOK?"], 250, 100), 0.0, 3.0),
      (text_png("t2", ["5 LISTS.", "THIS ONE: ON 0."], 250, 104), 3.0, 4.2),
      (text_png("t3", ["5-STAR HOTELS", "SINCE 2008"], 250, 100, strong=True), 4.2, 7.8),
      (text_png("ai3", ["AI picture"], 160, 44, **AIB), 4.2, 5.55),
      (text_png("t4", ["CHEFS.", "AIRLINES."], 250, 110, strong=True), 7.9, 10.2),
      (text_png("ai4", ["AI picture"], 160, 44, **AIB), 7.8, 8.8),
      (text_png("t5", ["YOU COULDN'T", "BUY IT"], 1380, 110), 10.25, 12.0),
      (text_png("t6a", ["NOW YOU CAN"], 1500, 120), 12.05, T_LV),
      (text_png("t6", ["LA VANILLE"], 1500, 150), T_LV, 14.4),
      (text_png("t7", ["BANGKOK + PHUKET"], 250, 96), 14.45, 15.6),
      (text_png("t8", ["GOING TO BANGKOK?", "SEND THIS"], 200, 82), 15.65, END),
      (text_png("handle", ["@lavanille.icecream"], 470, 64, font=FB, box=(0, 0, 0, 140), edge=False), 16.3, END),
      (text_png("credit", ["AI: hotel, plane, voice, music. Ice cream and shop: La Vanille."], 1700, 30, font=FS, edge=False, box=(0, 0, 0, 160)), 16.3, END)]

flash = f"{TMP}/flash.png"; Image.new("RGBA", (W, H), (255, 250, 238, 255)).save(flash)

# ---------- sound ----------
MU = P + "music/lv_house_20s_seed303.wav"; SN = P + "sounds/"
VOICE = [("v5_en_L1_seed33", 0.05, 1.05), ("v5_en_L2_seed22", 3.0, 1.0), ("v5_en_L3_seed11", 4.5, 1.1), ("v5_en_L4_seed44", 8.0, 1.0),
         ("v3_en_L4b_seed44", 10.25, 1.0), ("v3_en_L5_seed44", 12.05, 1.0), ("v5_en_L7_seed11", 14.45, 1.1), ("v5_en_L8_seed33", 15.9, 1.0)]
inp = ["-i", MU]; fc = []; n = 1
fc.append(f"[0:a]atrim=start=0.033,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
          f"volume=enable='between(t,12.0,12.3)':volume=0,afade=t=out:st={END - .6}:d=0.6,volume=0.40[mu]")
mix = ["[mu]"]
for f, at, g in [("scoop_curl.wav", 0.05, .45), ("lid_pop.wav", 5.3, .5), ("spoon_through_ice_cream.wav", 10.25, .5), ("tub_set_down.wav", 12.3, 1.0)]:
    inp += ["-i", SN + f]; fc.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g},adelay={int(at * 1000)}|{int(at * 1000)}[x{n}]"); mix.append(f"[x{n}]"); n += 1
for f, at, tempo in VOICE:
    inp += ["-i", VO + f + ".wav"]
    fc.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,atempo={tempo},adelay={int(at * 1000)}|{int(at * 1000)}[x{n}]"); mix.append(f"[x{n}]"); n += 1
fc.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0,apad,atrim=duration={END}[pre]")
pre = f"{TMP}/pre.wav"
run(["ffmpeg", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[pre]", pre])
I = float([l for l in subprocess.run(["ffmpeg", "-hide_banner", "-i", pre, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.splitlines() if l.strip().startswith("I:")][-1].split()[1])
aud = f"{TMP}/aud.wav"
run(["ffmpeg", "-y", "-i", pre, "-af", f"volume={-14 - I:.2f}dB,alimiter=limit=0.85:level=false", aud])

inp2 = ["-i", base] + sum([["-i", p] for p, _, _ in OV], []) + ["-loop", "1", "-t", str(END), "-i", flash, "-i", aud]
fi = len(OV) + 1
vf = f"[{fi}:v]format=rgba,fade=t=in:st=5.3:d=0.25:alpha=1,fade=t=out:st=5.55:d=0.15:alpha=1[fl];[0:v][fl]overlay=0:0[b0];[b0]"
# the mango label zone in bar 2 goes soft (y > 1410 of the 3x blow-up)
vf += f"split[m1][m2];[m2]crop={W}:510:0:1410,boxblur=28:2[mb];[m1][mb]overlay=0:1410:enable='between(t,0,3.0)'[b1];[b1]"
for k, (p, a, b) in enumerate(OV):
    vf += f"[{k + 1}:v]overlay=0:0:enable='between(t,{a},{b - .001})'"
    vf += f"[o{k}];[o{k}]" if k < len(OV) - 1 else "[vo]"
run(["ffmpeg", "-y", *inp2, "-filter_complex", vf, "-map", "[vo]", "-map", f"{fi + 1}:a", "-c:v", "libx264", "-crf", "17", "-preset", "slow",
     "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(END), "-movflags", "+faststart", OUT])
print("OK", OUT, "loudness in", I)
