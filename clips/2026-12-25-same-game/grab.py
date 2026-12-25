from playwright.sync_api import sync_playwright
import datetime
P='http://localhost:8099/match/premier-league/aston-villa-vs-liverpool-2026-12-30'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); c=b.new_context(viewport={'width':412,'height':900},device_scale_factor=2.7,is_mobile=True,has_touch=True,timezone_id='Europe/London')
    for cc in ['','in','us','th','au']:
        g=c.new_page(); g.clock.set_fixed_time(datetime.datetime(2026,12,28,12,15,tzinfo=datetime.timezone.utc)); g.goto(P+('?cc='+cc if cc else '')); g.wait_for_timeout(500)
        r=g.evaluate("(()=>{const h=document.querySelector('.hero').getBoundingClientRect(),p=document.querySelector('.gcc span').getBoundingClientRect();return [h.top,h.bottom,p.left,p.top,p.right,p.bottom]})()"); g.screenshot(path=f'pg_{cc or "none"}.png',clip={'x':0,'y':0,'width':412,'height':r[1]+5}); print(cc,[round(x) for x in r],g.inner_text('.gcd')); g.close()
    b.close()
