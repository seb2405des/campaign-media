# Cats Premier THAI mixer v2 (#2543 point 2: 20-31 s tighter, rat line card on time, sound to the last frame, 39 s). Was: Cats Premier THAI mixer (copy of cats_mix6, Thai takes of voices C, #2466 B / #2474). Old header: Cats Premier v2 mixer: voices + gags + audience + music M-A -> v2_audio.wav and v2_tl.json (timeline for show.html). 1 Jan 2027.
# usage: python cats_mix.py FLUFFY_TEMPO GUEST_TEMPO
import sys, os, json, subprocess, numpy as np, soundfile as sf
R = 48000
FF = os.path.expanduser("~/free-tools-test/filmenv/bin/ffmpeg")
C = "/mnt/c/Users/sebde/AppData/Local/Temp/claude/s/304908462082/scratchpad/campaign-media/posts/2027-01-04/cats-premier-arsenal-brentford/source-v2/"
MU = os.path.expanduser("~/free-tools-test/agent1/cats/music/")
FT, GT = float(sys.argv[1]), float(sys.argv[2])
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


def pauses(a):  # ends of all inner pauses, seconds
    w = int(R * .03); e = np.convolve(np.abs(a), np.ones(w) / w, "same") < .012
    out, i = [], 0
    while i < len(a):
        j = i
        while j < len(a) and e[j] == e[i]:
            j += 1
        if e[i] and i > 0 and j < len(a) and j - i > int(.05 * R): out.append(j / R)
        i = j
    return out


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


V = C + "voice/"
TP = "/home/lab/free-tools-test/agent1/cats/thai_full/pick/"
L = [("S", TP + "L01.wav"), ("F", TP + "L02.wav"), ("B", TP + "L03.wav"), ("S", TP + "L04.wav"), ("F", TP + "L05.wav"),
     ("S", TP + "L06.wav"), ("F", TP + "L07.wav"), ("B", TP + "L08.wav"), ("F", TP + "L09.wav"), ("S", TP + "L10.wav"),
     ("B", TP + "L11.wav"), ("F", TP + "L09.wav"), ("S", TP + "L13.wav"), ("B", TP + "L14.wav"), ("F", TP + "L15.wav")]
voice, fx, crowd_, ev = [], [], [], {}
TL, laughs = [], []
x = .05
G = .1
SW = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5
TAIL = float(sys.argv[5]) if len(sys.argv) > 5 else 5.1
TQ = float(sys.argv[6]) if len(sys.argv) > 6 else 1.25       # v2: lines 10, 11, 13 (20-31 s) faster, inner pauses squeezed
CARD = 2.3   # v4: seconds the bee swarm holds the picture before "Champions, or insects?"
for i, (w, p) in enumerate(L):
    if i == 11: continue                                           # v3: "Why will you win Tuesday?" cut (#2390 a)
    if i == 9:                                                     # mrrEEP before line 10
        voice.append((x, meow() * 1.6)); TL.append(dict(i=i, who="S", meow=1, at=round(x, 3), end=round(x + .34, 3))); x += .4
    a = line(p, TQ if i in (9, 10) else (FT if w == "F" else GT), hard=i in (9, 10, 12))
    TL.append(dict(i=i, who=w, at=round(x, 3), end=round(x + len(a) / R, 3))); voice.append((x, a))
    if i in (3, 7, 12, 13):
        pe = pause_end(a)
        if pe: TL[-1]["p2"] = round(x + pe - .05, 3)
        if i == 12:                                                # v2: the rat half starts at the inner pause nearest 55 % of the line
            ps = pauses(a); L_ = len(a) / R
            if ps: TL[-1]["p2"] = round(x + min(ps, key=lambda q: abs(q - .55 * L_)) - .05, 3)
    if w == "B" and i in (2, 7, 10, 13): fx.append((x + .25, scrape()))
    e = x + len(a) / R
    if i == 3: crowd_.append((e + .05, "ooh", .8)); laughs.append([e + .05, e + .6]); x = e + .6; continue   # "bleed"
    if i == 5:                                                     # "Lunch." silence, then the bun on Bins
        ev["bun"] = e + .5; fx += [(e + .35, whistle()), (e + .5, slam()), (e + .62, bonk()), (e + .8, birds(.9))]
        crowd_.append((e + .75, "laugh_big", 1.0)); laughs.append([e + .75, e + 2.0]); x = e + 1.2; continue
    if i == 7:                                                     # "shootout": silence, Fluffy at once after it
        crowd_.append((e + .45, "ooh", .7)); x = e + .45; continue
    if i == 8:                                                     # "That's five." then the football on Smugsy, sad trumpet after the ball
        ev["ball"] = e + .25; fx += [(e + .25, pow_()), (e + .4, boing() * .6)]
        ev["trumpet"] = e + .45; crowd_.append((e + .4, "laugh_big", 1.0)); laughs.append([e + .4, e + 1.0]); x = e + .75; continue
    if i == 10:                                                    # bin lid, boos
        ev["lid"] = TL[-1]["at"] + .35; fx.append((ev["lid"], bonk() * .7)); crowd_.append((e + .02, "boo", .9)); x = e + .3; continue
    if i == 12:                                                    # rain cloud over Bins from "Even mice learn"
        ev["cloud_on"] = e - .2; fx.append((e - .2, thunder()))
        crowd_.append((e + .05, "laugh_small", .8)); laughs.append([e + .05, e + .3])
    if i == 13:                                                    # v4: lid up on "brought", the swarm pours out on "bees!", the cloud flees
        ev["lidup"] = max(TL[-1].get("p2", 0), TL[-1]["at"] + (e - TL[-1]["at"]) * .5) - .05; ev["swarm"] = e - .5; ev["cloud_off"] = ev["lidup"] - .15
        fx.append((ev["lidup"], bonk() * .5)); fx.append((ev["cloud_on"] + .3, drizzle(max(.4, ev["cloud_off"] - ev["cloud_on"] - .3)) * .12))
        crowd_.append((e + .05, "ooh", .9)); x = e + SW; continue
    if i == 14:                                                    # smash, silence, wig, mrrEEP, freeze
        sm = e + .85; ev["smash"] = sm; fx.append((sm, smash())); fx.append((ev["swarm"], buzz(sm - ev["swarm"], TL[-1]["at"] - ev["swarm"])))
        voice.append((sm + .62, meow(.45) * 1.6)); TL.append(dict(i=15, who="S", meow=1, at=round(sm + .62, 3), end=round(sm + 1.07, 3)))
        ev["card"] = sm + CARD; voice.append((sm + 1.1, load(V + "takes/B_laugh_v0.wav") * 1.1)); TL.append(dict(i=15, who="B", laugh=1, at=round(sm + 1.1, 3), end=round(sm + 2.86, 3)))
        crowd_.append((sm + 1.2, "laugh_big", 1.0)); laughs.append([sm + 1.2, sm + CARD + .4]); fx.append((sm + 1.0, birds(1.4) * .8))
        x = sm + TAIL; continue
    x = e + G
LEN = x
N = int(LEN * R)
vo = np.zeros(N, np.float32)
for at, a in voice:
    j = int(at * R); vo[j:j + len(a)] += a[:N - j]
sp = rms(vo[np.abs(vo) > .02])
fxo = np.zeros(N, np.float32)
for at, a in fx:
    j = int(at * R); pk = np.abs(a).max() + 1e-6; a = a / max(pk, .5) * sp * 2.2; fxo[j:j + len(a)] += a[:N - j]
cr = np.zeros(N, np.float32)
for at, nm, g in crowd_:
    a = load(C + f"sfx/{nm}.wav"); j = int(at * R); a = a / rms(a) * sp * 10 ** (-9 / 20) * g
    nxt = min([z["at"] for z in TL if z["at"] > at + .02] + [LEN]) - .06          # never over a word: fade out before the next line
    m = max(0, int((nxt - at) * R)); a = a[:m].copy(); fo = min(len(a), int(.12 * R))
    if fo: a[-fo:] *= np.linspace(1, 0, fo)
    cr[j:j + len(a)] += a[:N - j]


# ---- music M-A: fanfare, wrong note, groove that stops dead, drum build, bad fanfare at the end
def seg(x, a, d, fi=.01, fo=.03):
    y = x[int(a * R):int((a + d) * R)].copy(); n = len(y)
    y[:int(fi * R)] *= np.linspace(0, 1, int(fi * R)); y[n - int(fo * R):] *= np.linspace(1, 0, int(fo * R)); return y


mu = np.zeros(N, np.float32)
op = load(MU + "ma_open_seed11.wav"); gr = load(MU + "ma_groove_seed11.wav" if False else MU + "ma_groove_seed22.wav")
tr = load(MU + "sad_trumpet_seed11.wav"); db = load(MU + "drum_build_seed22.wav")
wr = load(MU + "sad_trumpet_seed11.wav", "asetrate=48000*1.045,aresample=48000")
bad = load(MU + "ma_open_seed11.wav", "asetrate=48000*0.94,aresample=48000,vibrato=f=6:d=0.4")
gg = lambda y, db_: sp / rms(y) * 10 ** (-db_ / 20)


def put(o, y, at, g=1.0):
    j = int(at * R); y = y[:max(0, len(o) - j)]; o[j:j + len(y)] += y * g


a = seg(op, 2.25, 1.55, fo=.02); put(mu, a, 0, gg(a, 13))
a = seg(wr, .5, .42); put(mu, a, 1.55, gg(a, 11))
stops = [(TL[5]["end"], TL[6]["at"] - .05), (TL[7]["end"], TL[10]["at"] - .05)]      # dead after "Lunch." and after "shootout" to line 10
t13 = [z for z in TL if z["i"] == 12 and not z.get("meow")][0]["at"]
runs = [(2.0, stops[0][0]), (stops[0][1], stops[1][0]), (stops[1][1], t13)]
pos = 8.3
for a0, a1 in runs:
    y = seg(gr, pos, a1 - a0, fi=.005, fo=.02); put(mu, y, a0, gg(seg(gr, 8.3, 8, 0.01, 0.01), 15)); pos += a1 - a0
    if pos > 27: pos = 8.3
y = seg(db, .8, ev["smash"] - t13, fo=.01); put(mu, y, t13, gg(y, 15))                    # drum build to the smash
a = seg(tr, .5, 0.85, fo=.3); put(mu, a, ev["trumpet"], gg(a, 7))                          # sad trumpet after the ball
a = seg(bad, 2.4, LEN - ev["card"], fo=.35); put(mu, a, ev["card"], gg(a, 11))   # v2: to the last frame                   # the opening again, played badly
mix = vo + fxo * .55 + cr + mu
# loudness to -14 LUFS, limiter
sf.write("/tmp/mx_pre.wav", np.stack([mix, mix], 1), R)
I = float([l for l in subprocess.run([FF, "-hide_banner", "-i", "/tmp/mx_pre.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.splitlines() if l.strip().startswith("I:")][-1].split()[1])
subprocess.run([FF, "-v", "error", "-y", "-i", "/tmp/mx_pre.wav", "-af", f"volume={-14 - I:.2f}dB,alimiter=limit=0.79:level=false", C + "th2_audio.wav"], check=True)
amp = [float(np.sqrt(np.mean(vo[int(n / 24 * R):int((n + 1) / 24 * R)] ** 2))) * (.13 / .12) for n in range(int(LEN * 24))]
json.dump(dict(length=round(LEN, 3), smash=round(ev["smash"], 3), tl=TL, amp=amp, laughs=laughs, ev=ev), open(C + "th2_tl.json", "w"))
print("LENGTH", round(LEN, 2), "smash", round(ev["smash"], 2), "ev", {k: round(v, 2) for k, v in ev.items()})
