"""python3 cliprender.py <page> shots t1,t2,...   test frames on one sheet (out/_clip.jpg)
   python3 cliprender.py <page> <from> <to|0> out.mp4   film, 30 pictures a second"""
import sys,subprocess,os,io
from shoot import *
page,a=sys.argv[1],sys.argv[2]; port=serve()
with sync_playwright() as p:
    br=browser(p); pg=br.new_page(viewport={'width':1080,'height':1920}); pg.on('pageerror',lambda e:print('err',e)); pg.goto(f'http://127.0.0.1:{port}/pages/{page}.html'); pg.wait_for_function("document.title==='ready'",timeout=120000)
    def shot(t): pg.evaluate(f'seek({t})'); return pg.screenshot(type='jpeg',quality=92)
    if a=='shots':
        from PIL import Image
        T=[float(x) for x in sys.argv[3].split(',')]; im=[Image.open(io.BytesIO(shot(t))).resize((324,576),Image.LANCZOS) for t in T]; n=7; R=(len(im)+n-1)//n
        S=Image.new('RGB',(n*330,R*582),'#666'); [S.paste(m,((i%n)*330,(i//n)*582)) for i,m in enumerate(im)]; S.save('out/_clip.jpg',quality=88)
    else:
        a=int(a); b=int(sys.argv[3]); out=sys.argv[4]; tot=int(round(pg.evaluate('TOTAL')*30)); b=min(b,tot) if b else tot; tmp=out+'.tmp.mp4'
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',tmp],stdin=subprocess.PIPE)
        for f in range(a,b): ff.stdin.write(shot(f/30))
        ff.stdin.close()
        if ff.wait()==0: os.rename(tmp,out); print('done',out,b-a)
    br.close()
