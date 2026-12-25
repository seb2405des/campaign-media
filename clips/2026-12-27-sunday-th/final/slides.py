from playwright.sync_api import sync_playwright
R="/home/claude/campaign/boxingday"
def route(r):
    u=r.request.url
    if "/__stage" in u: r.fulfill(path="/home/claude/campaign/sunday-th/stage.html",content_type="text/html; charset=utf-8")
    elif "/__font" in u: r.fulfill(path=R+"/fonts/noto-sans-thai-thai-wght-normal.woff2",content_type="font/woff2")
    elif "/watch/in/th/th" in u: r.fulfill(path=R+"/build/week-th.html",content_type="text/html; charset=utf-8")
    else: r.abort()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    for n in range(2,6):
        g=b.new_page(viewport={"width":1080,"height":1920}); g.on("pageerror",lambda e:print("ERR",e))
        g.clock.install(time="2026-12-25T03:00:00Z"); g.route("**/*",route); g.goto("https://eventglobe.app/__stage")
        g.evaluate("n=>init(n)",n); g.wait_for_timeout(300)
        g.screenshot(path=f"/home/claude/campaign/sunday-th/frames/page-{n}.png",type="png"); g.close()
    b.close()
