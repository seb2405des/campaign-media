# Cats Premier v2 renderer (Windows Chrome). usage: python render.py TIMELINE.json all|st T1 T2 ...
import json, sys, os, pathlib
from playwright.sync_api import sync_playwright
D = json.load(open(sys.argv[1])); S = json.load(open("script.json", encoding="utf-8")); mode = sys.argv[2]
n = int(D["length"] * 12)
fr, out = (range(n), "fr") if mode == "all" else ([int(float(x) * 12) for x in sys.argv[3:]], "st")
os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    pg = b.new_page(viewport=dict(width=1080, height=1920)); pg.goto(pathlib.Path("show.html").resolve().as_uri())
    pg.evaluate("([d,s])=>{D=d;S=s}", [D, S]); pg.evaluate("document.fonts.load('40px Anton')"); pg.wait_for_timeout(300)
    for f in fr: pg.evaluate("f=>draw(f)", f); pg.screenshot(path=f"{out}/{f:04d}.jpg", type="jpeg", quality=92)
    b.close()
