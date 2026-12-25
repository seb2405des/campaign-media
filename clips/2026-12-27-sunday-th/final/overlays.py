from playwright.sync_api import sync_playwright
F="/home/claude/campaign/boxingday/fonts/noto-sans-thai-thai-wght-normal.woff2"
CSS='''@font-face{font-family:"NST";src:url(/__font.woff2);font-weight:100 900}
*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:transparent;color:#fff;font-family:NST,Inter,system-ui,sans-serif}
.sh{position:absolute;left:0;width:1080px;height:760px;background:linear-gradient(#05070fee,#05070f00)}
.sb{position:absolute;left:0;bottom:0;width:1080px;height:520px;background:linear-gradient(#05070f00,#05070fdd)}
.t{position:absolute;left:0;width:1080px;text-align:center;font-weight:800;text-shadow:0 3px 28px #05070f}
.big{top:150px;font-size:118px;line-height:150px}.sub{font-size:52px;font-weight:700;color:#7dd3fc}
.ai{position:absolute;left:44px;bottom:44px;font-size:26px;font-weight:600;color:#ffffffaa;font-family:Inter,system-ui,sans-serif}
.url{position:absolute;left:0;width:1080px;bottom:150px;text-align:center;font-size:58px;font-weight:800;font-family:Inter,system-ui,sans-serif;letter-spacing:-.03em}'''
O={"t1":'<div class="sh" style="top:0"></div><div class="t sub" style="top:110px">อาทิตย์ 27 ธ.ค.</div><div class="t big" style="top:190px">คืนวันอาทิตย์นี้<br>ดูบอลช่องไหน?</div><div class="ai">AI-generated</div>',
   "t6":'<div class="sh" style="top:0"></div><div class="t big" style="top:170px;font-size:104px;line-height:138px">ทุกนัดของทีมคุณ<br>ลงปฏิทินมือถือ</div><div class="ai">AI-generated</div>',
   "t7":'<div class="sh" style="top:0"></div><div class="sb"></div><div class="t big" style="top:190px">แตะเดียวจบ</div><div class="url">eventglobe.app</div><div class="ai">AI-generated</div>'}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    for k,h in O.items():
        g=b.new_page(viewport={"width":1080,"height":1920})
        g.route("**/*",lambda r: r.fulfill(path=F,content_type="font/woff2") if "/__font" in r.request.url else (r.fulfill(body="<!doctype html><meta charset=utf-8><style>"+CSS+"</style><body>"+O[r.request.url.split("#")[0].rsplit("/",1)[1]]+"</body>",content_type="text/html; charset=utf-8") if "/ov/" in r.request.url else r.abort()))
        g.goto("https://local.test/ov/"+k); g.evaluate("document.fonts.load('800 80px NST','ไ').then(()=>document.fonts.ready)"); g.wait_for_timeout(250)
        g.screenshot(path=f"frames/{k}.png",omit_background=True); g.close()
    b.close()
