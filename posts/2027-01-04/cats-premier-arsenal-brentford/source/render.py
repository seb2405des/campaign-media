import json,sys,subprocess,os
from playwright.sync_api import sync_playwright
D=json.load(open("show3.json")); S=json.load(open("script.json")); mode=sys.argv[1]
n=int(D["length"]*12)
if mode=="all": fr=range(n); out="fr"
else: fr=[int(float(x)*12) for x in sys.argv[2:]]; out="st"
os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page(viewport=dict(width=1080,height=1920)); pg.goto("file://"+os.path.abspath("show.html"))
    pg.evaluate("([d,s])=>{D=d;S=s}",[D,S]); pg.evaluate("document.fonts.load('40px Anton')")
    for f in fr: pg.evaluate("f=>draw(f)",f); pg.screenshot(path=f"{out}/{f:04d}.jpg",type="jpeg",quality=92)
    b.close()
