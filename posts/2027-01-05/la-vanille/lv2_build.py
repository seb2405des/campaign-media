# LA VANILLE v2 (#2459, #2464, #2465). 8 bars of the house track (100 bpm, bar 2.4 s) = 19.2 s.
# Only La Vanille's own film and photos for the ice cream; the hotel corridor is the one AI picture.
# python lv2_build.py en|th VOICEPICKS.json OUT.mp4
import json, os, subprocess, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

L, PICKS, OUT = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8")), sys.argv[3]
R = os.path.dirname(os.path.abspath(__file__)) + "/.."
B = R + "/brand/"; FILM = R + "/brand_film.mp4"; P = R + "/parts/clips/2026-12-29-la-vanille/"
HOTEL = "//wsl.localhost/Ubuntu-24.04/home/lab/free-tools-test/wan14_out/w14_lvh_hotel_dome_s4242_00001_.mp4"
TMP = R + "/v2/tmp_" + L; os.makedirs(TMP, exist_ok=True)
W, H, FPS, BAR, BEAT = 1080, 1920, 30, 2.4, 0.6
PINK = (225, 0, 87); BLACK = (12, 12, 12); WHITE = (255, 255, 255)
FT = "C:/Windows/Fonts/segoeuil.ttf" if L == "en" else "C:/Windows/Fonts/LeelUIsl.ttf"
FTS = "C:/Windows/Fonts/segoeuisl.ttf" if L == "en" else "C:/Windows/Fonts/LeelUIsl.ttf"
def font(sz, semi=False): return ImageFont.truetype(FTS if semi else FT, sz, layout_engine=ImageFont.Layout.RAQM)

def run(cmd):
    r = subprocess.run([c for c in cmd if c not in ("-v", "error")] if False else cmd, capture_output=True, text=True)
    if r.returncode: print("FFMPEG FAIL", r.stderr[-1500:]); raise SystemExit(1)

# ---------- words on screen (few, thin, never over the ice cream) ----------
TX = {"en": dict(t1=["YOU COULDN'T BUY", "THIS ICE CREAM"], t2=["ONLY HOTELS COULD"], t4="lavanille",
                 t6=["NOW FOR EVERYONE"], shops="Thong Lo · Sala Daeng · Phra Khanong · Phuket", grab="or order on Grab",
                 t8=["VANILLA", "OR MANGO?"], ai="AI picture",
                 credit="Voice, music, hotel shot: AI. Ice cream: La Vanille."),
      "th": dict(t1=["คนทั่วไป", "ซื้อไม่ได้"], t2=["มีแต่โรงแรมห้าดาว"], t4="lavanille",
                 t6=["วันนี้ใครก็กินได้"], shops="ทองหล่อ · ศาลาแดง · พระโขนง · ภูเก็ต", grab="หรือสั่งผ่าน Grab",
                 t8=["วานิลลา", "หรือ มะม่วง?"], ai="ภาพ AI",
                 credit="เสียง ดนตรี ภาพโรงแรม: AI · ไอศกรีม: La Vanille")}[L]

def text_png(name, lines, y, size, color, spacing=1.18, track=0, band=None, semi=False):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = font(size, semi)
    hs = [d.textbbox((0, 0), s, font=f) for s in lines]
    tot = sum(b[3] - b[1] for b in hs) + (len(lines) - 1) * int(size * (spacing - 1))
    if band:
        mw = max(b[2] - b[0] for b in hs) + len(max(lines, key=len)) * track
        d.rectangle([(W - mw) / 2 - 36, y - 26, (W + mw) / 2 + 36, y + tot + 30], fill=band)
    yy = y
    for s, b in zip(lines, hs):
        if track:
            wd = sum(d.textlength(c, font=f) for c in s) + track * (len(s) - 1); x = (W - wd) / 2
            for c in s: d.text((x, yy - b[1]), c, font=f, fill=color); x += d.textlength(c, font=f) + track
        else:
            d.text(((W - (b[2] - b[0])) / 2 - b[0], yy - b[1]), s, font=f, fill=color)
        yy += (b[3] - b[1]) + int(size * (spacing - 1))
    p = f"{TMP}/{name}.png"; im.save(p); return p

# ---------- picture pieces ----------
def film(name, pieces, cx, dur, w=608):
    """pieces: [(in, out, speed)] from the brand film, cropped to a 9:16 slice centred on cx, joined = speed ramp."""
    parts = []
    for i, (a, b, sp) in enumerate(pieces):
        p = f"{TMP}/{name}_{i}.mp4"
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", FILM, "-an", "-vf",
             f"crop={w}:1080:{cx - w // 2}:0,setpts=PTS/{sp},fps={FPS},scale={W}:{int(1080 * W / w) if w != 608 else H}:flags=lanczos,crop={W}:{H},eq=saturation=1.06,unsharp=5:5:0.5",
             "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", p]); parts.append(p)
    return cat(name, parts, dur)

def cat(name, parts, dur):
    lst = f"{TMP}/{name}.txt"; open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    p = f"{TMP}/{name}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-vf", f"tpad=stop_mode=clone:stop_duration=3,trim=duration={dur},setpts=PTS-STARTPTS",
         "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", str(FPS), p]); return p

def frames(name, dur, draw):
    """draw(i, t, img) -> PIL image; piped to ffmpeg."""
    p = f"{TMP}/{name}.mp4"; n = int(round(dur * FPS))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", p], stdin=subprocess.PIPE)
    for i in range(n): ff.stdin.write(draw(i, i / FPS).convert("RGB").tobytes())
    ff.stdin.close(); ff.wait(); return p

_cache = {}
def img(f, h):
    k = (f, h)
    if k not in _cache:
        im = Image.open(B + f).convert("RGBA"); im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS); _cache[k] = im
    return _cache[k]

def paste(bg, im, cx, cy, s=1.0, rot=0.0):
    if s != 1.0: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    bg.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

ease = lambda x: 1 - (1 - min(1, max(0, x))) ** 3

TUB = {"vanilla": "KFBoEfU2JgyIntrrD7vShI0deRk.png", "mango": "wY6mO9WkOSjHyX4zaQqkYJfGOU.png", "pistachio": "51HoMzHdtXtPQaR2eVt9J45eOs.png",
       "strawberry": "6G5imVSAIm5rRZLxcf9WT9sUToM.png", "coconut": "77wk3ir9MwgHn470TZcMeWTB0E.png", "cookies": "BY9E09ubJl5hR06OkXjGhGfojU.png",
       "triple": "CAVVgZ4dW4MHKcuBgSzjY71ZU.png", "macadamia": "GV3mqyspzQLdQrFXRzCfSa5Zt0.png", "vbc": "MFUZ7OGUTsn22TX9jdRYsSpTM.png",
       "saltcar": "OsOFsZlmkQ7ImNaWP3l1aEVtt8.png", "cpb": "Vw05UfwdL9aytJFMw0rQKGOumU.png", "choc": "pZwweZNcNPEpFbTlLlbU96VQoM.png",
       "passion": "qThroBmURlcf1hCp8JvV9VIXIQ.png"}
SCOOP = {"vanilla": "XCgpx7r0Fl8N6CJcHgFUpgEY8.png", "mango": "U32ThaiPYmMnk986Mq36H6iOSsU.png", "pistachio": "I2gab8RxkQM8Z3OoYYoUmsjBE8.png",
         "strawberry": "Vv6FXJ6AiUnEgksy0rRyV3qeVeU.png", "coconut": "PTRciPdgZmtoms5OeMKW2RqRP3s.png", "cookies": "wLNJn644d4vnXSo0e1uloyUdtaw.png",
         "triple": "BpAhEDIzW22yZBzYVdVWYxZBvw.png", "macadamia": "lQhOj9c8iQemknECgBi7Bqbs0.png", "vbc": "96pEYsc4N0hewhs2ARdaTDPsKvQ.png",
         "saltcar": "T9HZgxiYP45pKFBEv7KTGueDGuM.png", "cpb": "hsRqNtjz897Is43hzTdnmmOgg.png", "choc": "4BPNVxPgHksnhoJak7ssc8Ak.png",
         "passion": "ZeBOtMpcvBOKY48nNINCQewdBfg.png"}
COL = {"vanilla": (238, 232, 220), "mango": (247, 196, 0), "pistachio": (120, 150, 70), "strawberry": (214, 30, 45), "coconut": (150, 200, 80),
       "cookies": (25, 75, 170), "triple": (105, 95, 60), "macadamia": (225, 190, 150), "vbc": (190, 185, 185), "saltcar": (200, 140, 50),
       "cpb": (95, 45, 160), "choc": (110, 75, 45), "passion": (245, 140, 30)}

segs = []
# bar 1, 0.0-2.4: real mango scoop, fast in then slow as the ball curls
segs.append(film("s1", [(0.0, 1.3, 1.6), (1.3, 2.2, 0.56)], 1250, BAR))
# bar 2, 2.4-4.3: the one AI picture, the door shuts; 4.3-4.8 black
hp = f"{TMP}/s2a.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", HOTEL, "-an", "-vf", f"setpts=PTS/2.6,fps={FPS},scale={W}:{H}:flags=lanczos", "-t", "1.9", "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", hp])
bk = frames("s2b", 0.5, lambda i, t: Image.new("RGB", (W, H), (0, 0, 0)))
segs.append(cat("s2", [hp, bk], BAR))
# bar 3, 4.8-7.2: out of the black, spoon through vanilla, very close, fast then slow
segs.append(film("s3", [(4.5, 5.3, 1.4), (5.3, 6.6, 0.68)], 1060, BAR, w=520))
# bar 4, 7.2-9.6: full pink, the white tub lands on the beat (7.8), the wordmark
tubv = img(TUB["vanilla"], 900)
def s4(i, t):
    bg = Image.new("RGBA", (W, H), PINK + (255,)); land = BEAT
    if t < land: y = -600 + (1060 + 600) * (t / land) ** 2; sq = 1.0
    else: k = t - land; y = 1060 - 26 * math.exp(-9 * k) * abs(math.sin(k * 22)); sq = 1 - .05 * math.exp(-14 * k)
    s = 1 + .035 * max(0, t - land) / (BAR - land)
    im = tubv.resize((int(tubv.width * s), int(tubv.height * s * sq)), Image.BILINEAR); paste(bg, im, W / 2, y)
    return bg
segs.append(frames("s4", BAR, s4))
# bars 5 and 6, 9.6-14.4: the flavour run, each in its own colour: two on the beat, ten on the half beat, vanilla last and slow
RUN = [("choc", BEAT), ("pistachio", BEAT)] + [(k, BEAT / 2) for k in ["strawberry", "mango", "cookies", "coconut", "saltcar", "cpb", "macadamia", "passion", "vbc", "triple"]] + [("vanilla", BEAT)]
assert abs(sum(d for _, d in RUN) - 2 * BAR) < 1e-6, sum(d for _, d in RUN)
T0 = np.cumsum([0] + [d for _, d in RUN])
def s5(i, t):
    j = int(np.searchsorted(T0, t + 1e-6) - 1); j = min(j, len(RUN) - 1); k, d = RUN[j]; u = t - T0[j]
    bg = Image.new("RGBA", (W, H), COL[k] + (255,))
    e = ease(u / min(d, .22)); sc = img(SCOOP[k], 760); tb = img(TUB[k], 760)
    paste(bg, sc, W / 2 + (1 - e) * 160, 560, .9 + .1 * e)
    paste(bg, tb, W / 2, 1330 + (1 - e) * 90)
    return bg
segs.append(frames("s5", 2 * BAR, s5))
# bar 7, 14.4-16.8: the tuk-tuk, already half in at the first frame, brakes, rocks
tuk = img("9fZBrRMKHkkVsuYcH12xlnM3ik.png", 1000)
def s6(i, t):
    bg = Image.new("RGBA", (W, H), (248, 214, 226, 255)); k = ease(t / .45)
    x = W / 2 + (1 - k) * 560; rot = 0 if t < .45 else -2.4 * math.exp(-6 * (t - .45)) * math.sin((t - .45) * 18)
    paste(bg, tuk, x, 1150, 1.0, rot); return bg
segs.append(frames("s6", BAR, s6))
# bar 8, 16.8-19.2: vanilla left, mango right, both moving
lp, rp = f"{TMP}/s7l.mp4", f"{TMP}/s7r.mp4"
run(["ffmpeg", "-v", "error", "-y", "-ss", "6.75", "-t", "0.71", "-i", FILM, "-an", "-vf", f"crop=304:1080:1130:0,setpts=PTS/0.3,fps={FPS},scale=540:1920:flags=lanczos", "-t", str(BAR), "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", lp])
run(["ffmpeg", "-v", "error", "-y", "-ss", "2.3", "-t", "2.1", "-i", FILM, "-an", "-vf", f"crop=304:1080:1250:0,setpts=PTS/0.9,fps={FPS},scale=540:1920:flags=lanczos", "-t", str(BAR), "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", rp])
sp = f"{TMP}/s7.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", lp, "-i", rp, "-filter_complex", "[0:v][1:v]hstack,tpad=stop_mode=clone:stop_duration=1[v]", "-map", "[v]", "-t", str(BAR), "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", sp])
segs.append(sp)
base = cat("base", segs, 8 * BAR)

# ---------- words ----------
OV = [(text_png("t1", TX["t1"], 1500, 96, WHITE, track=4, band=(0, 0, 0, 150), semi=True), 0.0, 2.4),
      (text_png("ai", [TX["ai"]], 150, 34, WHITE, band=(0, 0, 0, 120), semi=True), 2.4, 4.3),
      (text_png("t2", TX["t2"], 300, 88, WHITE, track=4, semi=True), 2.4, 4.3),
      (text_png("t4", [TX["t4"]], 1620, 120, WHITE, track=18), 7.8, 9.6),
      (text_png("t6", TX["t6"], 250, 92, BLACK, track=4, semi=True), 14.4, 16.8),
      (text_png("shops", [TX["shops"]], 1640, 40, BLACK, semi=True), 14.6, 16.8),
      (text_png("grab", [TX["grab"]], 1710, 40, BLACK, semi=True), 14.6, 16.8),
      (text_png("t8", TX["t8"], 190, 96, WHITE, track=4, band=(0, 0, 0, 150), semi=True), 16.8, 19.2),
      (text_png("handle", ["@lavanille.icecream"], 1660, 52, WHITE, band=(225, 0, 87, 235), semi=True), 17.7, 19.2),
      (text_png("credit", [TX["credit"]], 1790, 30, WHITE, band=(0, 0, 0, 140), semi=True), 17.7, 19.2)]

# ---------- sound: music on the grid, a stop before the name, dry sounds on the beat, the voice ----------
MU = P + "music/lv_house_20s_seed303.wav"; SN = P + "sounds/"
inp = ["-i", base]; fc = []; n = 1
for p, a, b in OV: inp += ["-i", p]
vf = "[0:v]"
for k, (p, a, b) in enumerate(OV):
    vf += f"[{k + 1}:v]overlay=0:0:enable='between(t,{a},{b - .001})'"
    vf += f"[o{k}];[o{k}]" if k < len(OV) - 1 else "[vo]"
n = len(OV) + 1
inp += ["-i", MU]; mi = n; n += 1
# music: full to 4.3, silent 4.3-4.8 and 7.2-8.4 (the name stands alone), soft 4.8-7.2, back in full on the beat at 8.4
fc.append(f"[{mi}:a]atrim=start=0.033,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
          f"volume=enable='between(t,4.3,4.8)+between(t,7.2,8.4)':volume=0,volume=enable='between(t,4.8,7.2)':volume=0.45,"
          f"afade=t=out:st={8 * BAR - .6}:d=0.6,volume=0.42[mu]")
fx = [("tub_set_down.wav", 7.8, 1.0), ("lid_pop.wav", 4.8, .6), ("spoon_through_ice_cream.wav", 5.1, .5), ("scoop_curl.wav", 0.6, .45)]
mix = ["[mu]"]
for f, at, g in fx:
    inp += ["-i", SN + f]; fc.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g},adelay={int(at * 1000)}|{int(at * 1000)}[x{n}]"); mix.append(f"[x{n}]"); n += 1
for f, at in PICKS[L]:
    inp += ["-i", f]; fc.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.0,adelay={int(at * 1000)}|{int(at * 1000)}[x{n}]"); mix.append(f"[x{n}]"); n += 1
fc.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0,atrim=duration={8 * BAR}[pre]")
pre = f"{TMP}/pre.wav"
run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[pre]", pre])
I = float([l for l in subprocess.run(["ffmpeg", "-hide_banner", "-i", pre, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.splitlines() if l.strip().startswith("I:")][-1].split()[1])
aud = f"{TMP}/aud.wav"
run(["ffmpeg", "-v", "error", "-y", "-i", pre, "-af", f"volume={-14 - I:.2f}dB,alimiter=limit=0.85:level=false", aud])
inp2 = ["-i", base] + sum([["-i", p] for p, _, _ in OV], []) + ["-i", aud]
run(["ffmpeg", "-v", "error", "-y", *inp2, "-filter_complex", vf, "-map", "[vo]", "-map", f"{len(OV) + 1}:a", "-c:v", "libx264", "-crf", "17", "-preset", "slow",
     "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(8 * BAR), "-movflags", "+faststart", OUT])
print("OK", OUT, "loudness in", I)
