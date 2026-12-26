import subprocess,numpy as np,soundfile as sf
D='/home/claude/campaign-media/shots/2026-12-order3/voice/'; sr=48000; N=int(15.8*sr); o=np.zeros(N)
for at,f in [(.15,'line01'),(2.2,'line02'),(4.75,'line03'),(7.35,'line04'),(10.0,'line05'),(12.65,'line06_short_no_address')]:
    a,r0=sf.read(D+f+'.wav',dtype='float64'); assert r0==sr
    n=np.where(np.abs(a)>.02)[0]; a=a[max(0,n[0]-240):n[-1]+2400]; r=np.sqrt((a[np.abs(a)>.01]**2).mean()); a=np.tanh(a*(.13/r)/.9)*.9
    k=min(len(a),1200); a[-k:]*=np.linspace(1,0,k); s=int(at*sr); e=min(N,s+len(a)); o[s:e]+=a[:e-s]; print(f,at,round(at+len(a)/sr,2))
sf.write('clip3-th/voice_th.wav',o,sr)
