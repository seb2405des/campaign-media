# CATS PREMIER 2 (Man United v Newcastle) mixer: voices of #2538 + sale knocks, hits, crowd, music A that loses itself -> ep2_audio.wav, ep2_tl.json. 2 Jan 2027.
import sys, os, json, subprocess, numpy as np, soundfile as sf
R = 48000
FF = os.path.expanduser("~/free-tools-test/filmenv/bin/ffmpeg")
C1 = "/mnt/c/Users/sebde/AppData/Local/Temp/claude/s/304908462082/scratchpad/campaign-media/posts/2027-01-04/cats-premier-arsenal-brentford/source-v2/"
C = "/mnt/c/Users/sebde/AppData/Local/Temp/claude/s/304908462082/scratchpad/campaign-media/posts/2027-01-05/cats-premier-ep2-manutd-newcastle/source/"
MU = os.path.expanduser("~/free-tools-test/agent1/cats/music/")
TEMPO = {"G": float(sys.argv[1]) if len(sys.argv) > 1 else 1.0, "M": float(sys.argv[2]) if len(sys.argv) > 2 else 1.0, "F": 1.0, "N": 1.0}
rng = np.random.default_rng(5)


def load(p, af=None):
    cmd = [FF, "-v", "error", "-i", p] + (["-af", af] if af else []) + ["-ac", "1", "-ar", str(R), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()


def squeeze(a, keep=.16):
    w = int(R * .02)
    e = np.convolve(np.abs(a), np.ones(w) / w, "same") < .008
    out, i = [], 0
    while i < len(a):
        j = i
        while j < len(a) and e[j] == e[i]:
            j += 1
        seg = a[i:j]
        m = int(keep * R)
        if e[i] and len(seg) > m and i > 0 and j < len(a):
            seg = np.concatenate([seg[:m // 2], seg[-(m - m // 2):]])
        out.append(seg)
        i = j
    return np.concatenate(out)


def squeeze2(a, keep=.09, thr=.010):
    w = int(R * .03)
    e = np.convolve(np.abs(a), np.ones(w) / w, "same") < thr
    out, i = [], 0
    while i < len(a):
        j = i
        while j < len(a) and e[j] == e[i]:
            j += 1
        seg = a[i:j]; m = int(keep * R)
        if e[i] and len(seg) > m and i > 0 and j < len(a):
            seg = np.concatenate([seg[:m // 2], seg[-(m - m // 2):]])
        out.append(seg); i = j
    return np.concatenate(out)


def pause_end(a):  # end of the longest inner pause (for the punchline card)
    w = int(R * .03); e = np.convolve(np.abs(a), np.ones(w) / w, "same") < .012
    best, i = (0, None), 0
    while i < len(a):
        j = i
        while j < len(a) and e[j] == e[i]:
            j += 1
        if e[i] and i > 0 and j < len(a) and j - i > best[0]: best = (j - i, j)
        i = j
    return None if best[1] is None else best[1] / R


def line(p, tempo, hard=False):
    a = load(p, f"rubberband=tempo={tempo}:formant=preserved" if tempo != 1 else None)
    n = np.where(np.abs(a) > .01)[0]
    a = squeeze(a[max(0, n[0] - 200):n[-1] + 400])
    if hard: a = squeeze2(a)
    return a / np.sqrt(np.mean(a[np.abs(a) > .02] ** 2)) * .12


rms = lambda y: float(np.sqrt(np.mean(y ** 2)) + 1e-9)
t_ = lambda d: np.arange(int(d * R)) / R


# ---- small sounds, all made here
def bonk():
    t = t_(.35); f = 420 * np.exp(-t * 7)
    return (np.sin(2 * np.pi * np.cumsum(f) / R) * np.exp(-t * 11) * .8 + rng.normal(size=len(t)) * np.exp(-t * 60) * .3).astype(np.float32)


def slam():
    t = t_(.45); return ((np.sin(2 * np.pi * 70 * t) * .9 + rng.normal(size=len(t)) * .4) * np.exp(-t * 14)).astype(np.float32)


def whistle():
    t = t_(.45); f = 2200 - 1500 * t / .45
    return (np.sin(2 * np.pi * np.cumsum(f) / R) * .35 * np.minimum(1, t * 20)).astype(np.float32)


def pow_():
    t = t_(.3); return ((rng.normal(size=len(t)) * .7 + np.sin(2 * np.pi * 90 * t)) * np.exp(-t * 18)).astype(np.float32)


def boing():
    t = t_(.6); f = 300 + 120 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 3)
    return (np.sin(2 * np.pi * np.cumsum(f) / R) * np.exp(-t * 4) * .5).astype(np.float32)


def birds(d=1.0):
    o = np.zeros(int(d * R), np.float32)
    for i in range(7):
        t = t_(.09); f = 3200 + 1500 * np.sin(np.pi * t / .09) + rng.uniform(-300, 300)
        c = np.sin(2 * np.pi * np.cumsum(f) / R) * np.sin(np.pi * t / .09) * .25
        j = int(i * d / 7 * R); o[j:j + len(c)] += c[:len(o) - j]
    return o


def thunder():
    t = t_(1.4); n = rng.normal(size=len(t)).astype(np.float32)
    n = load_arr(n, "lowpass=f=180,lowpass=f=180")
    return (n * np.exp(-t * 2.2) * np.minimum(1, t * 8) * 3).astype(np.float32)


def drizzle(d):
    t = t_(d); n = rng.normal(size=len(t)).astype(np.float32)
    return (load_arr(n, "highpass=f=2500,lowpass=f=9000") * .12 * np.minimum(1, t * 4) * np.minimum(1, (d - t) * 4)).astype(np.float32)


def smash():
    t = t_(.8); s = rng.normal(size=len(t)) * np.exp(-t * 26) * .5
    for _ in range(26):
        o = rng.uniform(0, .22); f = rng.uniform(1800, 7000)
        s += (t > o) * np.sin(2 * np.pi * f * (t - o)) * np.exp(-np.clip(t - o, 0, 9) * rng.uniform(14, 40)) * .09
    return s.astype(np.float32)


def meow(d=.34):
    t = t_(d); x = t / d; f = 520 + 900 * np.sin(np.pi * np.clip(x * 1.15, 0, 1)) ** 1.5; ph = 2 * np.pi * np.cumsum(f) / R
    s = np.sin(ph) + .6 * np.sin(2 * ph) + .35 * np.sin(3 * ph) + .2 * np.sin(4 * ph)
    return (s * np.where(x < .3, .55 + .45 * np.sign(np.sin(2 * np.pi * 32 * t)), 1) * np.sin(np.pi * x) ** .6 * .10).astype(np.float32)


def scrape():
    t = t_(.12); return ((np.sin(2 * np.pi * (300 + 900 * t) * t) * .06 + rng.normal(size=len(t)) * .03) * np.exp(-t * 12)).astype(np.float32)


def buzz(d, drop):  # a swarm: many detuned buzzing saws, swelling, then low under Fluffy, gone at the smash (cut by the caller's length)
    t = t_(d); o = np.zeros(len(t), np.float32)
    for k in range(14):
        f = 190 + rng.uniform(-40, 60); ph = np.cumsum(2 * np.pi * (f + 14 * np.sin(2 * np.pi * rng.uniform(3, 8) * t + k)) / R)
        o += ((ph / np.pi) % 2 - 1).astype(np.float32) * (0.6 + 0.4 * np.sin(2 * np.pi * rng.uniform(.5, 2) * t + k))
    env = np.minimum(1, t / .6) * np.where(t < drop, 1, .35) * np.where(t > d - .15, np.maximum(0, (d - t) / .15), 1)
    y = o * env / 14 * .9
    return y.astype(np.float32)


def load_arr(a, af):
    sf.write("/tmp/mx_a.wav", a, R); return load("/tmp/mx_a.wav", af)



V2 = os.path.expanduser("~/free-tools-test/agent1/cats/ep2voice/")
# (line index 0-14, who, file, pause after). G = Bargain, M = Mothballs, F = Fluffy, N = Bins. Short gap at every change (#2538).
L = [(0, "G", "r2/BA_line01_seed33.wav", .3), (1, "M", "r2/MA_line02_seed33.wav", 1.2), (2, "G", "r2/BA_line03_seed33.wav", .9),
     (3, "F", "full/F_line04_seed33.wav", .3), (4, "M", "r2/MA_line05_seed33.wav", .9), (5, "N", "full/B_line06_v2.wav", 1.5),
     (6, "M", "r2/MA_line07_seed44.wav", .3), (7, "G", "r2/BA_line08_seed33.wav", 1.1), (8, "F", "full/F_line09_seed33.wav", .3),
     (9, "G", "full/B_line10_seed33.wav", .35), (10, "M", "full/M_line11_seed33.wav", .3), (11, "G", "full/B_line12_seed33.wav", .35),
     (12, "M", "full/M_line13_seed33.wav", 1.3), (13, "F", "full/F_line14_seed33.wav", 1.1), (14, "G", "full/B_line15_seed33.wav", 1.0)]
DROP12 = len(sys.argv) > 3 and sys.argv[3] == "drop12"


def knock():
    t = t_(.3); return ((np.sin(2 * np.pi * 180 * t) * .8 + rng.normal(size=len(t)) * .5) * np.exp(-t * 30)).astype(np.float32)


def flutter(d=.8):
    t = t_(d); n = rng.normal(size=len(t)).astype(np.float32); n = load_arr(n, "bandpass=f=900:width_type=h:w=800")[:len(t)]
    return (n * (.5 + .5 * np.sign(np.sin(2 * np.pi * 22 * t))) * np.minimum(1, (d - t) * 5) * .4).astype(np.float32)


def splat():
    t = t_(.5); n = rng.normal(size=len(t)).astype(np.float32); n = load_arr(n, "lowpass=f=900")[:len(t)]
    return ((n * 1.4 + np.sin(2 * np.pi * 60 * t)) * np.exp(-t * 9)).astype(np.float32)


def fallwhistle(d):
    t = t_(d); f = 1800 * np.exp(-t * .55) + 200
    return (np.sin(2 * np.pi * np.cumsum(f) / R) * .3 * np.minimum(1, t * 10)).astype(np.float32)


def rattle(d=.5):
    t = t_(d); return ((np.sin(2 * np.pi * 95 * t) * .5 + rng.normal(size=len(t)) * .3) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 18 * t))) * .4).astype(np.float32)


voice, fx, crowd_, ev, TL, laughs, sales = [], [], [], {}, [], [], []
x = .05
for i, w, f, gap in L:
    if DROP12 and i == 11: continue
    a = line(V2 + f, TEMPO.get(w, 1.0))
    if i == 8: a = load_arr(a, "highpass=f=700,lowpass=f=3200,volume=1.6")[:len(a)] * .9          # into his fist: thin and tinny
    at = x; e = at + len(a) / R
    TL.append(dict(i=i, who=w, at=round(at, 3), end=round(e, 3))); voice.append((at, a))
    if i == 0: sales.append(at); ev["stk"] = [at + .45, at + 1.5, at + 2.2]; fx += [(s, knock() * .35) for s in ev["stk"]]
    if i == 1: ev["moth"] = at - .25; fx.append((at - .25, flutter()))
    if i == 2: ev["hit1"] = e + .35; fx += [(e + .35, slam()), (e + .4, bonk())]; crowd_.append((e + .45, "laugh_big", 1.0)); laughs.append([e + .45, e + .9])
    if i == 3: ev["cardpull"] = at + .55; sales.append(at)
    if i == 4: ev["tremble"] = e + .1; fx.append((e + .1, rattle(.6)))
    if i == 5: ev["lidup"] = at - .45; fx.append((at - .45, scrape())); crowd_.append((e + .35, "laugh_big", 1.0)); laughs.append([e + .35, e + 1.5])
    if i == 6: ev["sign"] = at; sales.append(at); fx.append((at, knock() * .6))
    if i == 7: ev["gavel"] = [at + .12, at + .62, e - .05]; fx += [(s, knock()) for s in ev["gavel"]]; ev["lampwalk"] = e + .05; crowd_.append((e + .3, "ooh", .8))
    if i == 8: ev["mic"] = at; sales.append(at); fx.append((at, knock() * .6))
    if i == 9: ev["desk"] = at; sales.append(at); fx.append((at, knock() * .6)); crowd_.append((e + .05, "ooh", .7))
    if i == 10: fx.append((at, knock() * .6)); sales.append(at); crowd_.append((e + .05, "laugh_small", .8)); laughs.append([e + .05, e + .3])
    if i == 12: ev["cake"] = e + .6; fx.append((e + .6, splat())); crowd_.append((e + .7, "laugh_big", 1.0)); laughs.append([e + .7, e + 1.3]); ev["t13"] = at
    if i == 13: ev["floor"] = at - .5; ev["slide"] = e + .1; fx.append((e + .15, fallwhistle(1.0) * .6))
    if i == 14: ev["fall"] = e + 1.0; fx.append((e + 1.0, fallwhistle(3.5)))
    x = e + gap
ev["wig"] = ev["fall"] + 1.0; ev["sticker"] = ev["fall"] + 1.9
fx.append((ev["sticker"], slam())); fx.append((ev["sticker"], knock()))
crowd_.append((ev["sticker"] + .2, "laugh_big", 1.0)); laughs.append([ev["sticker"] + .2, ev["sticker"] + 2.6])
LEN = ev["sticker"] + 2.8
N = int(LEN * R)
vo = np.zeros(N, np.float32)
for at, a in voice:
    j = int(at * R); vo[j:j + len(a)] += a[:N - j]
sp = rms(vo[np.abs(vo) > .02])
fxo = np.zeros(N, np.float32)
for at, a in fx:
    if len(a) == 0: continue
    j = int(at * R); pk = np.abs(a).max() + 1e-6; a = a / max(pk, .5) * sp * 2.2; fxo[j:j + len(a)] += a[:N - j]
cr = np.zeros(N, np.float32)
for at, nm, g in crowd_:
    a = load(C1 + f"sfx/{nm}.wav"); j = int(at * R); a = a / rms(a) * sp * 10 ** (-9 / 20) * g
    nxt = min([z["at"] for z in TL if z["at"] > at + .02] + [LEN]) - .06
    m = max(0, int((nxt - at) * R)); a = a[:m].copy(); fo = min(len(a), int(.12 * R))
    if fo: a[-fo:] *= np.linspace(1, 0, fo)
    cr[j:j + len(a)] += a[:N - j]


# music A of episode 1: the groove loses a little more of itself at every sale; dead where the story says; one trumpet at line 13; nothing after the fall
def seg(x, a, d, fi=.01, fo=.03):
    y = x[int(a * R):int((a + d) * R)].copy(); n = len(y)
    y[:int(fi * R)] *= np.linspace(0, 1, int(fi * R)); y[n - int(fo * R):] *= np.linspace(1, 0, int(fo * R)); return y


def put(o, y, at, g=1.0):
    j = int(at * R); y = y[:max(0, len(o) - j)]; o[j:j + len(y)] += y * g


mu = np.zeros(N, np.float32)
op = load(MU + "ma_open_seed11.wav"); gr = load(MU + "ma_groove_seed22.wav"); tr = load(MU + "sad_trumpet_seed11.wav")
gg = lambda y, db_: sp / rms(y) * 10 ** (-db_ / 20)
T = {z["i"]: z for z in TL}
dead = [(T[1]["end"], T[2]["at"] - .02), (T[5]["end"], T[6]["at"] - .05), (T[12]["end"], ev["cake"] + .6)]
a = seg(op, 2.25, 1.55, fo=.02); put(mu, a, 0, gg(a, 14))
pos, t0 = 8.3, 1.55
cuts = sorted(set([t0] + [d for ab in dead for d in ab] + [s for s in sales if s > t0] + [T[12]["at"]]))
ref = gg(seg(gr, 8.3, 8, .01, .01), 15)
for a0, a1 in zip(cuts, cuts[1:]):
    if a1 > T[12]["at"] + 1e-6 or any(d0 - 1e-6 <= a0 < d1 - 1e-6 for d0, d1 in dead):
        continue
    n_sold = sum(1 for s in sales if s <= a0 + 1e-6)
    y = seg(gr, pos, a1 - a0, fi=.005, fo=.02); pos += a1 - a0
    if pos > 27: pos = 8.3
    if n_sold: y = load_arr(y, f"lowpass=f={max(700, 9000 - 1300 * n_sold)},highpass=f={min(500, 60 + 60 * n_sold)}")[:len(y)]
    put(mu, y, a0, ref * (1 - .07 * n_sold))
a = seg(tr, .5, min(2.6, T[12]["end"] - T[12]["at"] + .3), fo=.3); put(mu, a, T[12]["at"], gg(a, 12))    # only one trumpet at line 13
mix = vo + fxo * .55 + cr + mu
sf.write("/tmp/mx2_pre.wav", np.stack([mix, mix], 1), R)
I = float([l for l in subprocess.run([FF, "-hide_banner", "-i", "/tmp/mx2_pre.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.splitlines() if l.strip().startswith("I:")][-1].split()[1])
subprocess.run([FF, "-v", "error", "-y", "-i", "/tmp/mx2_pre.wav", "-af", f"volume={-14 - I:.2f}dB,alimiter=limit=0.79:level=false", C + "ep2_audio.wav"], check=True)
amp = [float(np.sqrt(np.mean(vo[int(n / 24 * R):int((n + 1) / 24 * R)] ** 2))) * (.13 / .12) for n in range(int(LEN * 24))]
json.dump(dict(length=round(LEN, 3), tl=TL, amp=amp, laughs=laughs, ev=ev, smash=ev["fall"]), open(C + "ep2_tl.json", "w"))
print("LENGTH", round(LEN, 2), "ev", {k: (round(v, 2) if not isinstance(v, list) else [round(q, 2) for q in v]) for k, v in ev.items()})
print("TL", [(z["i"], z["who"], z["at"], z["end"]) for z in TL])
