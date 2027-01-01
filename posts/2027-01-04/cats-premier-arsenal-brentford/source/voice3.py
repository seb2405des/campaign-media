"""Cats Premier: three silly cat voices from the free Kokoro voices. Tries several takes a line, keeps the one a listener understands best."""
import json, subprocess, re, difflib, numpy as np, soundfile as sf, sherpa_onnx, glob
from kokoro_onnx import Kokoro
R=24000; k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
d=glob.glob("models/sherpa-onnx-whisper-base.en")[0]+"/base.en-"
W=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",tokens=d+"tokens.txt",num_threads=2)
def hear(a):
    b=np.interp(np.arange(0,len(a),R/16000),np.arange(len(a)),a).astype("float32"); b=np.concatenate([np.zeros(4800,"float32"),b,np.zeros(8000,"float32")])
    s=W.create_stream(); s.accept_waveform(16000,b); W.decode_stream(s); return s.result.text.strip()
def ff(a,f):
    sf.write("/tmp/a.wav",a,R); subprocess.run(["ffmpeg","-y","-v","error","-i","/tmp/a.wav","-af",f,"-ar",str(R),"/tmp/b.wav"],check=True); return sf.read("/tmp/b.wav",dtype="float32")[0]
N=lambda t:re.sub(r"[^a-z0-9 ]","",t.lower().replace("-"," ").replace("catfight","cat fight").replace("4 0","four nil").replace("4-0","four nil").replace("shoot out","shootout").replace("11","one one").replace("number 7","number seven")).split()
def squeeze(a,keep=.13):
    e=np.convolve(np.abs(a),np.ones(480)/480,"same")<.006; out=[]; i=0
    while i<len(a):
        j=i
        while j<len(a) and e[j]==e[i]: j+=1
        seg=a[i:j]; m=int(keep*R)
        if e[i] and len(seg)>m: seg=np.concatenate([seg[:m//2],seg[-(m-m//2):]])
        out.append(seg); i=j
    return np.concatenate(out)
def take(w,t,v,s,p):
    a,_=k.create(t,voice=v,speed=s,lang="en-gb",trim=False); n=np.where(np.abs(a)>.006)[0]; a=squeeze(a[max(0,n[0]-700):n[-1]+700])
    a=ff(a,f"rubberband=pitch={p}:formant=shifted")
    if w=="S": a=ff(a,"highpass=f=180,equalizer=f=1300:t=q:w=1.2:g=6")
    if w=="B":
        x=np.arange(len(a))/R; a=a/np.abs(a).max(); a=ff(np.tanh(2.2*a*(1+.25*np.sign(np.sin(2*np.pi*74*x)))).astype("float32"),"highpass=f=160,equalizer=f=2200:t=q:w=1:g=4,lowpass=f=6800")
    if w=="F": a=ff(a,"bass=g=3:f=140,acompressor=threshold=0.1:ratio=3")
    return a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.13
T={"S":[(v,s,p) for v in("bf_emma","bf_isabella") for s in(1.1,1.0) for p in(1.34,1.28)],
   "B":[("bm_fable",s,p) for s in(1.3,1.2,1.1) for p in(1.38,1.3)],
   "F":[("bm_george",s,p) for s in(1.25,1.15,1.05) for p in(.74,.8)]}
T["S"]=[(v,s,p) for v in("bf_emma",) for s in(1.15,1.1,1.05,1.0,.95) for p in(1.34,1.3,1.26)]
def meow(d=.34):
    t=np.arange(int(d*R))/R; x=t/d; f=520+900*np.sin(np.pi*np.clip(x*1.15,0,1))**1.5; ph=2*np.pi*np.cumsum(f)/R
    s=np.sin(ph)+.6*np.sin(2*ph)+.35*np.sin(3*ph)+.2*np.sin(4*ph); return (s*np.where(x<.3,.55+.45*np.sign(np.sin(2*np.pi*32*t)),1)*np.sin(np.pi*x)**.6*.10).astype("float32")
def smash(d=.8):
    r=np.random.default_rng(3); t=np.arange(int(d*R))/R; s=r.normal(size=len(t))*np.exp(-t*26)*.5
    for _ in range(26):
        o=r.uniform(0,.22); f=r.uniform(1800,7000); s+=(t>o)*np.sin(2*np.pi*f*(t-o))*np.exp(-np.clip(t-o,0,9)*r.uniform(14,40))*.09
    return s.astype("float32")
def scrape():
    t=np.arange(int(.12*R))/R; r=np.random.default_rng(1); return (np.sin(2*np.pi*(300+900*t)*t)*.06+r.normal(size=len(t))*.03).astype("float32")*np.exp(-t*12).astype("float32")
L=json.load(open("script.json")); x=.05; C=[]; TL=[]; rep=[]
for i,(w,t,cap,fact,gap) in enumerate(L):
    if i==9: m=meow(); C.append((x,m)); TL.append(dict(i=i,who="S",meow=1,at=x,end=x+.34)); x+=.4
    best=None
    for v,s,p in T[w]:
        a=take(w,t,v,s,p)
        if not np.isfinite(a).all(): continue
        h=hear(a); q=difflib.SequenceMatcher(None,N(t),N(h)).ratio()
        if best is None or q>best[0]+.01: best=(q,a,h,(v,s,p))
        if q>=.99: break
    q,a,h,c=best; rep.append(f"{i+1:2d} {q:.2f} {c} said: {t} | heard: {h}"); print(rep[-1],flush=True)
    TL.append(dict(i=i,who=w,at=round(x,3),end=round(x+len(a)/R,3))); C.append((x,a))
    if w=="B": C.append((x+.25,scrape()))
    x+=len(a)/R+gap*.8
s=smash(); C.append((x,s)); sm=x; m=meow(.45); C.append((x+.55,m)); TL.append(dict(i=15,who="S",meow=1,at=x+.55,end=x+1)); x+=1.35
o=np.zeros(int(x*R),"float32")
for at,a in C: j=int(at*R); o[j:j+len(a)]+=a[:len(o)-j]
sf.write("show3.wav",np.clip(o,-.97,.97),R)
amp=[float(np.sqrt((o[int(n/24*R):int((n+1)/24*R)]**2).mean())) for n in range(int(x*24))]
json.dump(dict(length=x,smash=sm,tl=TL,amp=amp),open("show3.json","w")); rep.append(f"LENGTH {x:.1f}s  whole film heard: "+hear(o[:int(29*R)])); print(rep[-1]); open("READBACK.txt","w").write("\n".join(rep))
