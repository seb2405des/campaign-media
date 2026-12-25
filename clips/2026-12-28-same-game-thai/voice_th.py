import subprocess,numpy as np,soundfile as sf,io,re
D='/home/claude/campaign-media/shots/2026-12-order1/voice/line0%d.wav'; sr=48000; N=int(15.2*sr); o=np.zeros(N)
for i,(at,tempo) in enumerate([(.12,1),(2.28,1),(4.55,1),(5.78,1),(6.98,1),(8.33,1),(9.53,1),(10.42,1.1),(12.82,1)],1):
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',D%i,'-af',f'aresample={sr},atempo={tempo},pan=mono|c0=c0','-f','f32le','-'],capture_output=True).stdout; a=np.frombuffer(raw,np.float32).astype(float)
    act=np.abs(a)>.02; n=np.where(act)[0]; a=a[max(0,n[0]-240):n[-1]+2400]; r=np.sqrt((a[np.abs(a)>.01]**2).mean()); a=np.tanh(a*(.13/r)*1.0/.9)*.9
    f=min(len(a),1200); a[-f:]*=np.linspace(1,0,f); s=int(at*sr); e=min(N,s+len(a)); o[s:e]+=a[:e-s]; print(i,at,round(at+len(a)/sr,2))
sf.write('clip1/voice_th.wav',o,sr)
