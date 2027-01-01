from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); g=b.new_page(viewport=dict(width=1080,height=1920)); g.on("pageerror",lambda e:print(e)); g.goto("file://"+os.path.abspath("cats2.html")); g.evaluate("document.fonts.load('40px Anton')")
    for n in range(4): g.evaluate("n=>sheet(n)",n); g.screenshot(path=f"s{n}.png")
    b.close()