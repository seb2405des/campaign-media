"""Three vertical promo clips, drawn and scored entirely in code (no image, video or music model).
    python render.py <clip>      clip = boxing | sgtennis | bfm | all
Look: sunset colours on night blue, glow, haze, light grain, bold condensed type, cuts on the beat.
Music: synthesised here with numpy (instrumental). Fonts: Archivo + Instrument Serif (SIL OFL 1.1)."""
import math
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
OUT.mkdir(exist_ok=True)
W, H, FPS = 1080, 1920, 30
BPM = 100
BEAT = 60 / BPM
SR = 44100
HORIZON = 1180

NIGHT = (9, 10, 40)
PURPLE = (64, 18, 110)
PINK = (255, 46, 136)
ORANGE = (255, 138, 61)
TEAL = (25, 230, 209)
GOLD = (255, 205, 90)
VIOLET = (138, 61, 255)

HEAD_FONT = str(ROOT / "fonts" / "archivo-700.ttf")
SERIF_FONT = str(ROOT / "fonts" / "instrument-serif.ttf")
SMALL_FONT = str(ROOT / "fonts" / "archivo-latin.ttf")


# ----------------------------------------------------------------------------- helpers
def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 4


def lerp(a, b, t):
    return a + (b - a) * t


def vgrad(h, stops):
    """stops: list of (pos 0..1, rgb). Returns (h, 3) float array."""
    ys = np.linspace(0, 1, h)
    out = np.zeros((h, 3))
    for c in range(3):
        out[:, c] = np.interp(ys, [s[0] for s in stops], [s[1][c] for s in stops])
    return out


# ----------------------------------------------------------------------------- text
class Line:
    """One line of text, pre-rendered with its glow. style: head | accent | small | url."""

    def __init__(self, text, style="head", size=None, maxw=960, glow=PINK, fill=None):
        self.text = text
        if style == "accent":
            font_path, squeeze, size = SERIF_FONT, 1.0, size or 96
        elif style == "small":
            font_path, squeeze, size = SMALL_FONT, 1.0, size or 40
        else:
            font_path, squeeze, size = HEAD_FONT, 0.8, size or 190
        # shrink to fit
        while True:
            font = ImageFont.truetype(font_path, size)
            if style == "small":
                try:
                    font.set_variation_by_axes([600])
                except Exception:
                    pass
            l, t, r, b = font.getbbox(text)
            if (r - l) * squeeze <= maxw or size < 30:
                break
            size = int(size * 0.94)
        pad = 60 if style != "small" else 24
        tw, th = r - l, b - t
        mask = Image.new("L", (tw + 2 * pad, th + 2 * pad), 0)
        ImageDraw.Draw(mask).text((pad - l, pad - t), text, font=font, fill=255)
        if squeeze != 1.0:
            mask = mask.resize((int(mask.width * squeeze), mask.height), Image.LANCZOS)
        w, h = mask.size
        if fill is None:
            fill = "grad" if style in ("accent", "url") else (255, 255, 255)
        if fill == "grad":
            g = vgrad(h, [(0, (255, 250, 232)), (0.5, (255, 222, 150)), (1, (255, 176, 200))]).astype(np.uint8)
            col = Image.fromarray(np.repeat(g[:, None, :], w, axis=1), "RGB")
        else:
            col = Image.new("RGB", (w, h), fill)
        core = col.convert("RGBA")
        core.putalpha(mask)
        layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        if style != "small":
            # dark drop shadow first, so light type reads even over the sun
            sh = mask.filter(ImageFilter.GaussianBlur(12)).point(lambda v: int(min(255, v * 1.3)))
            shadow = Image.new("RGBA", (w, h), (24, 4, 40, 0))
            shadow.putalpha(sh)
            layer.alpha_composite(shadow, (0, 8))
            for radius, strength in ((22, 0.55), (7, 0.8)):
                gl = mask.filter(ImageFilter.GaussianBlur(radius))
                gl = gl.point(lambda v, s=strength: int(min(255, v * s * 1.6)))
                glow_img = Image.new("RGBA", (w, h), glow + (0,))
                glow_img.putalpha(gl)
                layer = Image.alpha_composite(layer, glow_img)
        else:
            sh = mask.filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.8))
            shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            shadow.putalpha(sh)
            layer = Image.alpha_composite(layer, shadow)
        self.img = Image.alpha_composite(layer, core)
        self.pad = pad


class Item:
    """A Line placed in a scene: centre y, entry delay (s), entry direction."""

    def __init__(self, line, y, delay=0.0, direction=1, x=540):
        self.line, self.y, self.delay, self.dir, self.x = line, y, delay, direction, x


class Scene:
    def __init__(self, b0, b1, items, floor_shift=0.0):
        self.t0, self.t1, self.items = b0 * BEAT, b1 * BEAT, items


# ----------------------------------------------------------------------------- background
class Backdrop:
    def __init__(self, seed, floor="grid"):
        rng = np.random.default_rng(seed)
        self.floor = floor
        sky = vgrad(HORIZON, [(0, (6, 6, 30)), (0.35, NIGHT), (0.62, PURPLE), (0.86, (190, 40, 120)), (1, (255, 110, 90))])
        ground = vgrad(H - HORIZON, [(0, (40, 8, 60)), (0.25, (16, 6, 38)), (1, (4, 4, 16))])
        bg = np.concatenate([sky, ground])[:, None, :].repeat(W, axis=1)
        # stars
        for _ in range(140):
            x, y = rng.integers(0, W), rng.integers(0, int(HORIZON * 0.55))
            bg[y, x] = np.minimum(255, bg[y, x] + rng.integers(60, 180))
        self.base = bg.astype(np.float32)
        # sun (separate so it can drift)
        r = 330
        yy, xx = np.mgrid[-r:r, -r:r]
        d = np.sqrt(xx ** 2 + yy ** 2)
        disc = np.clip(r - d, 0, 1.5) / 1.5
        cols = vgrad(2 * r, [(0, (255, 232, 120)), (0.5, ORANGE), (1, PINK)])[:, None, :]
        stripes = np.ones((2 * r, 1))
        for k in range(8):
            y0 = int(r * 1.05 + k * (r * 0.95 / 8))
            th = 3 + k * 2.2
            stripes[y0:int(y0 + th)] = 0
        a = disc * stripes
        sun = np.zeros((2 * r, 2 * r, 4), np.float32)
        sun[..., :3] = cols
        sun[..., 3] = a
        self.sun = sun
        gy, gx = np.mgrid[0:HORIZON, 0:W]
        gd = np.sqrt((gx - W / 2) ** 2 + (gy - (HORIZON - 120)) ** 2)
        self.sun_glow = (np.exp(-(gd / (r * 1.6)) ** 2) * 0.6)[..., None].astype(np.float32) * np.array(ORANGE, np.float32)
        # skyline silhouette
        sky_mask = np.zeros((260, W), np.float32)
        x = 0
        while x < W:
            bw = int(rng.integers(30, 90))
            bh = int(rng.integers(30, 230)) if abs(x - W / 2) > 260 else int(rng.integers(20, 90))
            sky_mask[260 - bh:, x:x + bw] = 1
            # lit windows
            for wy in range(260 - bh + 10, 255, 18):
                for wx in range(x + 6, x + bw - 6, 14):
                    if rng.random() < 0.18:
                        sky_mask[wy:wy + 5, wx:wx + 4] = 2
            x += bw + int(rng.integers(0, 8))
        self.skyline = sky_mask
        self.grain = [rng.normal(0, 3.2, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
        vy, vx = np.mgrid[0:H, 0:W]
        v = ((vx - W / 2) / (W * 0.75)) ** 2 + ((vy - H / 2) / (H * 0.7)) ** 2
        self.vignette = np.clip(1 - 0.55 * v, 0.35, 1)[..., None].astype(np.float32)

    def floor_layer(self, t):
        """Neon floor drawn at half resolution: perspective grid, or a tennis court."""
        hw, hh = W // 2, (H - HORIZON) // 2
        img = Image.new("L", (hw, hh), 0)
        img2 = Image.new("L", (hw, hh), 0)
        dr, dr2 = ImageDraw.Draw(img), ImageDraw.Draw(img2)
        cx, f, cam_h = hw / 2, 260, 1.6
        scroll = (t * 2.2) % 2.0

        def proj(X, Z):
            return cx + X * f / Z, cam_h * f / Z

        for k in range(1, 40):
            Z = k * 2.0 - scroll
            if Z < 0.6:
                continue
            _, y = proj(0, Z)
            dr.line([(0, y), (hw, y)], fill=int(min(255, 150 + 700 / Z)), width=2 if Z < 6 else 1)
        for X in range(-30, 31, 3):
            dr.line([proj(X, 0.6), proj(X, 200)], fill=170, width=2)
        if self.floor == "court":
            Z0 = 4.5 + 3.0 * (0.5 + 0.5 * math.sin(t * 0.5))  # court breathes toward the camera
            L, Wd, Ws, Sv = 23.77, 10.97 / 2, 8.23 / 2, 6.40
            segs = [((-Wd, 0), (Wd, 0)), ((-Wd, L), (Wd, L)), ((-Wd, 0), (-Wd, L)), ((Wd, 0), (Wd, L)),
                    ((-Ws, 0), (-Ws, L)), ((Ws, 0), (Ws, L)), ((-Ws, L / 2 - Sv), (Ws, L / 2 - Sv)),
                    ((-Ws, L / 2 + Sv), (Ws, L / 2 + Sv)), ((0, L / 2 - Sv), (0, L / 2 + Sv))]
            for (x1, z1), (x2, z2) in segs:
                dr2.line([proj(x1, Z0 + z1), proj(x2, Z0 + z2)], fill=255, width=3)
            dr2.line([proj(-Wd - 0.9, Z0 + L / 2), proj(Wd + 0.9, Z0 + L / 2)], fill=200, width=5)
        g1 = np.asarray(img, np.float32) / 255
        g1 = g1 + np.asarray(img.filter(ImageFilter.GaussianBlur(4)), np.float32) / 255 * 1.6
        g2 = np.asarray(img2, np.float32) / 255
        g2 = g2 + np.asarray(img2.filter(ImageFilter.GaussianBlur(6)), np.float32) / 255 * 2.0
        layer = g1[..., None] * np.array(TEAL, np.float32) * 0.9 + g2[..., None] * np.array(PINK, np.float32)
        # fade near the horizon
        fade = np.linspace(0.3, 1, hh)[:, None, None] ** 0.8
        layer = layer * fade
        return np.asarray(Image.fromarray(np.clip(layer, 0, 255).astype(np.uint8)).resize((W, H - HORIZON), Image.BILINEAR), np.float32)

    def frame(self, t, flash):
        img = self.base.copy()
        # sun, drifting up slightly
        r = self.sun.shape[0] // 2
        sx, sy = W // 2, int(HORIZON - 120 - 25 * math.sin(t * 0.35))
        img[:HORIZON] += self.sun_glow
        y0, y1 = sy - r, min(sy + r, HORIZON)
        s = self.sun[: y1 - y0]
        reg = img[y0:y1, sx - r:sx + r]
        img[y0:y1, sx - r:sx + r] = reg * (1 - s[..., 3:]) + s[..., :3] * s[..., 3:]
        # skyline
        sk = self.skyline
        ys = HORIZON - sk.shape[0]
        reg = img[ys:HORIZON]
        build = (sk >= 1)[..., None]
        reg = np.where(build, np.array((22, 6, 44), np.float32), reg)
        reg = np.where((sk == 2)[..., None], np.array((255, 190, 120), np.float32), reg)
        img[ys:HORIZON] = reg
        # haze band at the horizon
        band = np.exp(-((np.arange(H) - HORIZON) / 70.0) ** 2)[:, None, None]
        img += band * np.array((255, 80, 140), np.float32) * 0.45
        # floor
        img[HORIZON:] += self.floor_layer(t)
        # moving light leak
        lx = W * (0.2 + 0.6 * (0.5 + 0.5 * math.sin(t * 0.6)))
        ly = H * 0.3
        yy = np.arange(0, H, 8)[:, None]
        xx = np.arange(0, W, 8)[None, :]
        leak = np.exp(-(((xx - lx) / 420) ** 2 + ((yy - ly) / 520) ** 2))
        leak = np.asarray(Image.fromarray((leak * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32)[..., None] / 255
        img += leak * np.array(ORANGE, np.float32) * 0.18
        img *= 1 + flash
        return img


# ----------------------------------------------------------------------------- compositing
def place(frame_img, item, scene, t):
    line = item.line
    lt = t - scene.t0 - item.delay
    if lt < 0:
        return
    out_t = scene.t1 - t
    p = ease_out(lt / 0.32)
    alpha = min(1.0, lt / 0.12)
    scale = lerp(1.18, 1.0, p)
    dx = (1 - p) * 260 * item.dir
    dy = 4 * math.sin(2 * math.pi * (t / (BEAT * 4)) + item.y * 0.01)
    if out_t < 0.12:  # exit whip
        q = 1 - out_t / 0.12
        dx += -q * 180 * item.dir
        alpha *= 1 - q
    img = line.img
    if abs(scale - 1) > 0.004:
        img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.BILINEAR)
    if alpha < 0.999:
        a = img.getchannel("A").point(lambda v, al=alpha: int(v * al))
        img = img.copy()
        img.putalpha(a)
    x = int(item.x + dx - img.width / 2)
    y = int(item.y + dy - img.height / 2)
    # motion-blur ghosts while it flies in
    if p < 0.7:
        for k, ga in ((1, 0.35), (2, 0.18)):
            gimg = img.copy()
            gimg.putalpha(img.getchannel("A").point(lambda v, g=ga: int(v * g)))
            paste(frame_img, gimg, x + int(k * 40 * item.dir * (1 - p)), y)
    paste(frame_img, img, x, y)


def paste(dst, src, x, y):
    """alpha_composite that tolerates layers hanging off the frame."""
    l, t = max(0, -x), max(0, -y)
    r, b = min(src.width, W - x), min(src.height, H - y)
    if r <= l or b <= t:
        return
    dst.alpha_composite(src.crop((l, t, r, b)), (x + l, y + t))


def render(name, scenes, seed, floor, still_t, audio_key, total):
    bd = Backdrop(seed, floor)
    n = int(round(total * FPS))
    audio = make_music(total, audio_key, [s.t0 for s in scenes], url_t=scenes[-1].t0, seed=seed)
    wav = OUT / f"{name}.wav"
    write_wav(wav, audio)
    tmp = OUT / f"{name}.master.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "12",
                           "-pix_fmt", "yuv420p", str(tmp)], stdin=subprocess.PIPE)
    cuts = [s.t0 for s in scenes]
    for i in range(n):
        t = i / FPS
        sc = max([s for s in scenes if s.t0 <= t + 1e-9], key=lambda s: s.t0)
        since_cut = t - max(c for c in cuts if c <= t + 1e-9)
        since_beat = t % BEAT
        flash = 0.10 * math.exp(-since_cut * 9) + 0.03 * math.exp(-since_beat * 10)
        bg = bd.frame(t, flash)
        bg = bg * bd.vignette
        g = bd.grain[(i // 2) % len(bd.grain)]
        bg += np.asarray(Image.fromarray(g).resize((W, H), Image.NEAREST))[..., None]
        fr = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert("RGBA")
        for it in sc.items:
            place(fr, it, sc, t)
        # camera: slow push inside each scene, punch-in on every cut
        z = 1.0 + 0.035 * min(1, since_cut / 2.4) + 0.06 * math.exp(-since_cut * 12)
        fr = fr.convert("RGB")
        if z > 1.0005:
            cw, ch = W / z, H / z
            fr = fr.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
        if abs(t - still_t) < 0.5 / FPS:
            fr.save(OUT / f"{name}.png")
        ff.stdin.write(fr.tobytes())
    ff.stdin.close()
    ff.wait()
    final = OUT / f"{name}.mp4"
    common = ["-c:v", "libx264", "-preset", "slow", "-b:v", "1500k", "-maxrate", "2100k", "-bufsize", "3000k",
              "-pix_fmt", "yuv420p", "-profile:v", "high", "-r", str(FPS)]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp), *common, "-pass", "1", "-passlogfile", str(OUT / name),
                    "-an", "-f", "mp4", "NUL"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp), "-i", str(wav), *common, "-pass", "2",
                    "-passlogfile", str(OUT / name), "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-shortest",
                    "-movflags", "+faststart", str(final)], check=True)
    print(f"{final.name}: {final.stat().st_size / 1e6:.2f} MB")


# ----------------------------------------------------------------------------- music
def write_wav(path, x):
    x = np.clip(x, -1, 1)
    pcm = (x * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def lowpass(x, cutoff):
    """Cheap FFT low-pass (smooth roll-off)."""
    X = np.fft.rfft(x)
    fr = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / np.sqrt(1 + (fr / cutoff) ** 4)
    return np.fft.irfft(X, len(x))


def make_music(total, key, cuts, url_t, seed):
    rng = np.random.default_rng(seed)
    n = int(total * SR)
    t = np.arange(n) / SR
    mixL = np.zeros(n)
    mixR = np.zeros(n)
    midi = lambda m: 440 * 2 ** ((m - 69) / 12)  # noqa: E731
    # i - VI - III - VII in a minor key: warm, sunset
    prog = [(0, 3, 7), (-4, 0, 3), (3, 7, 10), (-2, 2, 5)]
    root = 41 + key  # F1-ish
    bar = 4 * BEAT
    side = np.ones(n)
    # kick pattern (beats within a bar): 0, 1.5, 2, 3.5  -> laid-back, bass-heavy
    kicks = []
    nb = int(total / BEAT) + 1
    for b in range(nb):
        kicks.append(b * BEAT if b % 4 in (0, 2) else None)
        if b % 4 == 1:
            kicks.append((b + 0.5) * BEAT)
        if b % 8 == 7:
            kicks.append((b + 0.5) * BEAT)
    kicks = [k for k in kicks if k is not None]
    for kt in kicks:
        i0 = int(kt * SR)
        L = int(0.45 * SR)
        if i0 >= n:
            continue
        tt = np.arange(min(L, n - i0)) / SR
        f = 45 + 110 * np.exp(-tt * 30)
        ph = 2 * np.pi * np.cumsum(f) / SR
        k = np.sin(ph) * np.exp(-tt * 6.5) * 0.95
        k += np.random.default_rng(1).normal(0, 1, len(tt)) * np.exp(-tt * 200) * 0.15
        mixL[i0:i0 + len(tt)] += k
        mixR[i0:i0 + len(tt)] += k
        dl = np.arange(n - i0)
        side[i0:] = np.minimum(side[i0:], 1 - 0.65 * np.exp(-dl / SR * 9))
    # clap on 2 and 4
    for b in range(nb):
        if b % 2 == 1:
            i0 = int(b * BEAT * SR)
            L = int(0.25 * SR)
            if i0 >= n:
                continue
            tt = np.arange(min(L, n - i0)) / SR
            nz = rng.normal(0, 1, len(tt))
            env = np.exp(-tt * 18) * (1 + 0.6 * (np.sin(2 * np.pi * 90 * tt) > 0) * (tt < 0.03))
            c = np.diff(nz, prepend=0) * env * 0.28
            mixL[i0:i0 + len(tt)] += c
            mixR[i0:i0 + len(tt)] += c * 0.9
    # hats: swung 16ths, open hat on the off-beat
    for s in range(int(total / (BEAT / 4)) + 1):
        tt0 = s * BEAT / 4 + (0.035 if s % 2 else 0)
        i0 = int(tt0 * SR)
        if i0 >= n:
            continue
        opn = s % 4 == 2
        L = int((0.22 if opn else 0.05) * SR)
        tt = np.arange(min(L, n - i0)) / SR
        nz = np.diff(rng.normal(0, 1, len(tt) + 1)) * np.exp(-tt * (14 if opn else 70))
        g = (0.09 if opn else 0.05) * (1.0 if s % 2 == 0 else 0.7)
        pan = 0.35 if s % 2 else -0.35
        mixL[i0:i0 + len(tt)] += nz * g * (1 - pan)
        mixR[i0:i0 + len(tt)] += nz * g * (1 + pan)
    # pad chords (detuned saws, low-passed), pumped by the kick
    pad = np.zeros(n)
    padR = np.zeros(n)
    for ci in range(int(total / bar) + 1):
        ch = prog[ci % len(prog)]
        i0, i1 = int(ci * bar * SR), min(n, int((ci + 1) * bar * SR))
        if i0 >= n:
            continue
        tt = np.arange(i1 - i0) / SR
        env = np.minimum(1, tt / 0.08) * np.minimum(1, (i1 - i0 - np.arange(i1 - i0)) / (0.05 * SR))
        for iv in ch:
            for det, side_ in ((-0.12, 0), (0.12, 1)):
                fq = midi(root + 24 + iv + det)
                saw = 2 * ((fq * tt) % 1) - 1
                (pad if side_ == 0 else padR)[i0:i1] += saw * env * 0.05
    pad, padR = lowpass(pad, 1400), lowpass(padR, 1400)
    mixL += pad * side
    mixR += padR * side
    # bass: sub sine + a little drive, root of each chord, eighth-note pulse with octave pops
    bass = np.zeros(n)
    for e in range(int(total / (BEAT / 2)) + 1):
        i0 = int(e * BEAT / 2 * SR)
        if i0 >= n:
            continue
        ci = int((e * BEAT / 2) // bar)
        rt = root + prog[ci % len(prog)][0] + (12 if e % 4 == 3 else 0)
        L = int(BEAT / 2 * SR * 0.92)
        tt = np.arange(min(L, n - i0)) / SR
        fq = midi(rt)
        s = np.sin(2 * np.pi * fq * tt) + 0.3 * np.sin(4 * np.pi * fq * tt)
        env = np.minimum(1, tt / 0.01) * np.exp(-tt * 2.5)
        bass[i0:i0 + len(tt)] += np.tanh(1.8 * s) * env * 0.42
    mixL += bass * side
    mixR += bass * side
    # bright pluck arpeggio in the second half (sparkle)
    scale = [0, 3, 5, 7, 10, 12, 15]
    for s in range(int(total / (BEAT / 2))):
        tt0 = s * BEAT / 2
        if tt0 < total * 0.35:
            continue
        i0 = int(tt0 * SR)
        L = int(0.3 * SR)
        tt = np.arange(min(L, n - i0)) / SR
        note = root + 48 + scale[(s * 3 + s // 4) % len(scale)]
        fq = midi(note)
        p = (np.sin(2 * np.pi * fq * tt) + 0.4 * np.sin(2 * np.pi * 2 * fq * tt)) * np.exp(-tt * 12) * 0.06
        pan = 0.5 if s % 2 else -0.5
        mixL[i0:i0 + len(tt)] += p * (1 - pan)
        mixR[i0:i0 + len(tt)] += p * (1 + pan)
    # riser into the final card, impact on it
    r0, r1 = int(max(0, url_t - 2 * BEAT) * SR), int(url_t * SR)
    tt = np.arange(r1 - r0) / SR
    nz = lowpass(rng.normal(0, 1, r1 - r0), 3000) * (tt / max(tt[-1], 1e-3)) ** 2 * 0.25
    mixL[r0:r1] += nz
    mixR[r0:r1] += nz
    i0 = r1
    tt = np.arange(min(int(1.2 * SR), n - i0)) / SR
    boom = np.sin(2 * np.pi * (38 + 60 * np.exp(-tt * 12)) * tt) * np.exp(-tt * 3) * 0.6
    mixL[i0:i0 + len(tt)] += boom
    mixR[i0:i0 + len(tt)] += boom
    # master
    st = np.stack([mixL, mixR], 1)
    st = np.tanh(st * 1.1)
    st /= np.max(np.abs(st)) / 0.89
    fade = np.minimum(1, (n - np.arange(n)) / (0.6 * SR))[:, None]
    fade *= np.minimum(1, np.arange(n) / (0.01 * SR))[:, None]
    return st * fade


# ----------------------------------------------------------------------------- the three clips
def clip_boxing():
    L = Line
    s = [
        Scene(0, 2, [Item(L("BOXING DAY", size=200), 760), Item(L("Premier League", "accent", 110), 930, 0.15, -1)]),
        Scene(2, 4, [Item(L("WHERE TO WATCH", size=170), 740), Item(L("in Thailand", "accent", 120), 910, 0.15, -1)]),
        Scene(4, 6, [Item(L("SAT 26 DEC", size=210), 760), Item(L("Thailand time", "accent", 100), 930, 0.15, -1)]),
        Scene(6, 9, [Item(L("19:30", size=260, glow=TEAL), 600), Item(L("LEEDS UNITED", size=130), 800, 0.12),
                     Item(L("at", "accent", 100), 900, 0.2, -1), Item(L("ASTON VILLA", size=130), 1000, 0.28)]),
        Scene(9, 13, [Item(L("22:00", size=240, glow=TEAL), 420),
                      Item(L("AFC BOURNEMOUTH AT TOTTENHAM HOTSPUR", size=78, maxw=980), 620, 0.10),
                      Item(L("BRENTFORD AT IPSWICH TOWN", size=78, maxw=980), 740, 0.22, -1),
                      Item(L("BRIGHTON & HOVE ALBION AT FULHAM", size=78, maxw=980), 860, 0.34),
                      Item(L("SUNDERLAND AT EVERTON", size=78, maxw=980), 980, 0.46, -1)]),
        Scene(13, 17, [Item(L("SUN 27 DEC", size=170), 440, 0, 1),
                       Item(L("00:30", size=170, glow=TEAL), 640, 0.12), Item(L("LIVERPOOL AT HULL CITY", size=82, maxw=980), 770, 0.2, -1),
                       Item(L("03:00", size=170, glow=TEAL), 930, 0.32), Item(L("MANCHESTER CITY AT NEWCASTLE UNITED", size=82, maxw=980), 1060, 0.4, -1)]),
        Scene(17, 19, [Item(L("ALL ON", size=150), 640), Item(L("MONOMAX", size=230, fill="grad"), 820, 0.1, -1),
                       Item(L("Listed rights holder in Thailand. A single match's channel can differ.", "small", 34, 980), 1010, 0.25)]),
        Scene(19, 25, [Item(L("Sport on TV in Thailand", "accent", 96), 620),
                       Item(L("eventglobe.app", "url", 200, 1000, fill="grad"), 800, 0.1, -1),
                       Item(L("Times in Thailand time", "small", 40), 960, 0.3)]),
    ]
    return s, 25 * BEAT, 11 * BEAT


def clip_sgtennis():
    L = Line
    s = [
        Scene(0, 2, [Item(L("FIND A COURT", size=200), 780)]),
        Scene(2, 4, [Item(L("AND SOMEONE", size=180), 700), Item(L("TO PLAY WITH", size=180), 880, 0.12, -1)]),
        Scene(4, 6, [Item(L("in Singapore", "accent", 160), 780)]),
        Scene(6, 9, [Item(L("SAY WHICH COURTS", size=150), 600), Item(L("YOU'LL BE AT", size=150), 760, 0.12, -1),
                     Item(L("and when", "accent", 130), 930, 0.26)]),
        Scene(9, 11, [Item(L("SEE WHO ELSE", size=170), 700), Item(L("WILL BE THERE", size=170), 870, 0.12, -1)]),
        Scene(11, 13, [Item(L("MESSAGE THEM", size=200, glow=TEAL), 780)]),
        Scene(13, 15, [Item(L("FREE", size=330, fill="grad"), 720), Item(L("for adults who play tennis", "accent", 96), 930, 0.15, -1)]),
        Scene(15, 18, [Item(L("COURTS", size=170), 560), Item(L("PARTNERS", size=170), 730, 0.12, -1), Item(L("COACHES", size=170), 900, 0.24)]),
        Scene(18, 24, [Item(L("Tennis in Singapore", "accent", 100), 620),
                       Item(L("sgtennishub.com", "url", 200, 1000, fill="grad"), 800, 0.1, -1)]),
    ]
    return s, 24 * BEAT, 7.5 * BEAT


def clip_bfm():
    L = Line
    s = [
        Scene(0, 3, [Item(L("WHEREVER", size=200), 620), Item(L("THE TOUR", size=200), 800, 0.12, -1),
                     Item(L("takes you", "accent", 140), 980, 0.26)]),
        Scene(3, 5, [Item(L("FIND YOUR", size=170), 700), Item(L("HITTING PARTNER", size=170), 870, 0.12, -1)]),
        Scene(5, 7, [Item(L("YOUR DOUBLES", size=180), 700), Item(L("PARTNER", size=180), 870, 0.12, -1)]),
        Scene(7, 9, [Item(L("A COACH.", size=200), 700), Item(L("A PHYSIO.", size=200, glow=TEAL), 880, 0.15, -1)]),
        Scene(9, 11, [Item(L("SOMEONE TO SHARE", size=150), 700), Item(L("THE COACH WITH", size=150), 860, 0.12, -1)]),
        Scene(11, 14, [Item(L("ONE MAP", size=230, fill="grad"), 660),
                       Item(L("your city · your tournament · your dates", "accent", 80, 980), 860, 0.18, -1)]),
        Scene(14, 17, [Item(L("FREE", size=260, fill="grad"), 660), Item(L("for players and coaches on tour", "accent", 90, 980), 860, 0.15, -1)]),
        Scene(17, 24, [Item(L("Tennis people, wherever the tour takes you", "accent", 70, 980), 620),
                       Item(L("builtformatch.com", "url", 200, 1000, fill="grad"), 800, 0.1, -1)]),
    ]
    return s, 24 * BEAT, 12.5 * BEAT


CLIPS = {
    "boxing": ("eventglobe-boxing-day-th", clip_boxing, 11, "grid", 0),
    "sgtennis": ("sgtennishub-find-a-court", clip_sgtennis, 22, "court", 2),
    "bfm": ("builtformatch-free-for-players", clip_bfm, 33, "court", -1),
}

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    for key, (name, fn, seed, floor, akey) in CLIPS.items():
        if which in ("all", key):
            scenes, total, still = fn()
            render(name, scenes, seed, floor, still, akey, total)
