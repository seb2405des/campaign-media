# LA VANILLE v7 (#2543 point 5: proof and a place). Was: v4 (#2506 point 3): the riddle. What is under the silver dome? No name before bar 5.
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
END = 19.2; T_LV = 0
DOME = WO + "w14_lvd_hotel_dome_s4242_00001_.mp4"; PLANE = WO + "w14_lvp_plane_blind_s4242_00001_.mp4"
TMP = R + "/v7/tmp"; os.makedirs(TMP, exist_ok=True)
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
GL = CL + "scooping-gloves.mp4"; SH = CL + "shop-front-and-counter.mp4"
# A 0.0-3.6: REAL mango ball, tight, ball fills the picture, no rim
segs.append(clip("sA", FILM, 0.9, 2.05, 1.15 / 3.6, "crop=248:440:1150:60", 3.6))
# B 3.6-6.6: AI dome lifts fully (window cropped away), match cut to a REAL round scoop, no white frame
DC = "crop=iw*0.62:ih*0.62:iw*0.19:ih*0.38"
segs.append(cat("sB", [clip("sB1", DOME, 1.8, 3.3, 1.5 / 1.2, DC, 1.2),
                       clip("sB2", CL + "vanilla-scooping.mp4", 0.4, 2.6, 2.2 / 1.8, "crop=608:1080:236:0", 1.8)], 3.0))
# C 6.6-9.6: REAL red sorbet churning, then the chocolate ribbon once
segs.append(cat("sC", [clip("sC1", CL + "red-sorbet-churning.mp4", 8.0, 11.4, 3.4 / 1.5, "null", 1.5),
                       clip("sC2", CL + "chocolate-machine.mp4", 3.2, 6.6, 3.4 / 1.5, "crop=iw*0.8:ih*0.8:0:ih*0.04", 1.5)], 3.0))
# D 9.6-11.4: REAL vanilla scoop (only here)
segs.append(clip("sD", CL + "vanilla-scooping.mp4", 3.6, 7.0, 3.4 / 1.8, "crop=608:1080:236:0", 1.8))
# E 11.4-13.8: REAL shop front with the sign
segs.append(clip("sE", SH, 1.25, 1.74, 0.49 / 2.2, "minterpolate=fps=60:mi_mode=blend", 2.2))
# F 13.8-16.2: their own board (1 SCOOP 95), then the lower half: the cup with the name, a hand takes it
segs.append(cat("sF", [clip("sF1", SH, 12.3, 12.9, 0.6 / 0.8, "crop=360:640:240:330", 0.8),
                       clip("sF2", SH, 44.0, 47.0, 3.0 / 1.8, "crop=360:640:140:640", 1.8)], 2.6))
# G 16.2-19.2: eating-and-sharing, lowest third: two spoons, one cup, hands only
segs.append(clip("sG", FILM, 0.9, 2.05, 1.15 / 3.0, "crop=248:440:1150:60", 3.0))
base = cat("base", segs, END)

# ---------- words ----------
AIB = dict(font=FS, edge=False, box=(0, 0, 0, 150))
NAMES = ["TRUEID 2026", "CLEVER THAI 2024", "RABBITCARE 2024", "THE STANDARD 2021", "BK 2016"]
def name_png(k):
    f = ImageFont.truetype(FB, 64); im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y = 620 + k * 112; s = NAMES[k]; wd = d.textlength(s, font=f); x = (W - wd) / 2
    d.rounded_rectangle([x - 26, y - 14, x + wd + 26, y + 84], 12, fill=(255, 255, 255, 235))
    d.text((x, y), s, font=f, fill=(20, 20, 20))
    d.line([x - 14, y + 4, x + wd + 14, y + 66], fill=(225, 20, 30), width=11); d.line([x - 14, y + 66, x + wd + 14, y + 4], fill=(225, 20, 30), width=11)
    p = f"{TMP}/name{k}.png"; im.save(p); return p
OV = [(text_png("t1", ["5 BANGKOK", "ICE CREAM LISTS", "ALL MISSED THIS"], 230, 96), 0.0, 3.6)] + [(name_png(k), 1.5 + .4 * k, 3.6) for k in range(5)] + [
      (text_png("t2", ["HOTELS HAVE BOUGHT IT", "SINCE 2008"], 250, 74, strong=True), 3.7, 6.6),
      (text_png("ai2", ["AI picture"], 160, 44, **AIB), 3.9, 4.8),
      (text_png("t3", ["CHEFS AND", "AIRLINES TOO"], 250, 100, strong=True), 7.3, 9.6),
      (text_png("t4", ["FOR YEARS,", "YOU COULDN'T BUY IT"], 1380, 88), 9.65, 11.4),
      (text_png("t5", ["NOW YOU CAN"], 200, 110), 11.5, 13.6),
      (text_png("t5b", ["THONG LO · SALA DAENG", "PHRA KHANONG + PHUKET"], 370, 62, strong=True), 11.8, 13.6),
      (text_png("t6", ["95 BAHT A SCOOP"], 250, 104, strong=True), 14.4, 16.2),
      (text_png("t7", ["WHICH LIST", "ADDS IT FIRST?"], 200, 96, strong=True), 16.25, END),
      (text_png("handle", ["@lavanille.icecream"], 470, 64, font=FB, box=(0, 0, 0, 140), edge=False), 16.6, END),
      (text_png("credit", ["AI: hotel, voice, music. Ice cream, shop and board: La Vanille."], 1700, 30, font=FS, edge=False, box=(0, 0, 0, 160)), 16.6, END)]

flash = f"{TMP}/flash.png"; Image.new("RGBA", (W, H), (255, 250, 238, 255)).save(flash)

# ---------- sound ----------
MU = P + "music/lv_house_20s_seed303.wav"; SN = P + "sounds/"
VOICE = [("v6_en_L1_seed44", 0.05, 1.2), ("v5_en_L3_seed11", 3.9, 1.15), ("v5_en_L4_seed44", 7.3, 1.0),
         ("v3_en_L4b_seed44", 9.65, 1.0), ("v3_en_L5_seed44", 11.5, 1.0), ("v6_en_L6b_seed33", 14.15, 1.0), ("v7_en_L8c_seed44", 16.3, 1.0)]
inp = ["-i", MU]; fc = []; n = 1
fc.append(f"[0:a]atrim=start=0.033,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
          f"volume=enable='between(t,11.4,11.6)':volume=0,afade=t=out:st={END - .35}:d=0.35,volume=0.40[mu]")
mix = ["[mu]"]
for f, at, g in [("scoop_curl.wav", 0.05, .45), ("lid_pop.wav", 3.7, .5), ("spoon_through_ice_cream.wav", 9.65, .5)]:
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
vf = f"[{fi}:v]format=rgba,fade=t=in:st=30:d=0.25:alpha=1[fl];[0:v][fl]overlay=0:0[b0];[b0]"
# the mango label zone in bar 2 goes soft (y > 1410 of the 3x blow-up)
vf += f"split[m1][m2];[m2]crop={W}:510:0:1410,boxblur=28:2[mb];[m1][mb]overlay=0:1410:enable='between(t,30,31)'[b1];[b1]"
for k, (p, a, b) in enumerate(OV):
    vf += f"[{k + 1}:v]overlay=0:0:enable='between(t,{a},{b - .001})'"
    vf += f"[o{k}];[o{k}]" if k < len(OV) - 1 else "[vo]"
run(["ffmpeg", "-y", *inp2, "-filter_complex", vf, "-map", "[vo]", "-map", f"{fi + 1}:a", "-c:v", "libx264", "-crf", "17", "-preset", "slow",
     "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(END), "-movflags", "+faststart", OUT])
print("OK", OUT, "loudness in", I)
