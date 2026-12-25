"""Approved track (seed 404), three bars taken out so its wind-down lands on the end card, plus the voice."""
import numpy as np, soundfile as sf, subprocess
M='/home/claude/campaign-media/tests/free-tools-2026-12/round2/music/ace-step_natural_end_seed404.wav'
a,sr=sf.read(M); m=a.mean(1); L=int(.4*sr); best=None
for d in np.arange(7.1,7.3,.002):                     # exact length of three bars
    x=m[int(9.2*sr):int(11.6*sr)]; y=m[int((9.2+d)*sr):int((9.2+d)*sr)+len(x)]; c=float((x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum())); best=max(best or (-9,0),(c,d))
d=best[1]; print('three bars',round(d,3),'match',round(best[0],2))
cut=int(10.65*sr); f=int(.03*sr); w=np.linspace(0,1,f)[:,None]; j=cut+int(d*sr)
o=np.concatenate([a[:cut],a[cut:cut+f]*(1-w)+a[j:j+f]*w,a[j+f:]]); n=int(15.2*sr); o=o[:n] if len(o)>=n else np.vstack([o,np.zeros((n-len(o),2))])
e=int(.9*sr); o[-e:]*=np.linspace(1,0,e)[:,None]; sf.write('clip1/music.wav',o,sr)
print('level per 0.5 s',[int(20*np.log10(np.sqrt((o[int(i*.5*sr):int((i+1)*.5*sr)]**2).mean())+1e-6)) for i in range(30)])
t=np.arange(int(.05*sr))/sr; k=np.zeros((n,2)); q=int(5.3*sr); k[q:q+len(t)]+=(np.sin(2*np.pi*1900*t)*np.exp(-t*110)*.25)[:,None]; sf.write('clip1/tap.wav',k,sr)
