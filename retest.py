# Optional: pip install playwright; playwright install chromium; ffmpeg must be on PATH. Replaces game.png and demo.mp4.
from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess, time
root=Path(__file__).resolve().parent
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--disable-dev-shm-usage'])
    p=b.new_page(viewport={'width':1120,'height':718},record_video_dir='local_recordings',record_video_size={'width':1120,'height':718})
    failures=[];p.on('pageerror',lambda e:failures.append(str(e)))
    p.goto((root/'index.html').as_uri());p.wait_for_timeout(2200);p.keyboard.press('Space')
    assert p.evaluate("mode==='run'")
    # Exercise the real pad handlers on a timed run; no score state is injected.
    p.evaluate("""for(const [i,n] of notes.entries()) {if(i===8)continue;setTimeout(()=>window.dispatchEvent(new KeyboardEvent('keydown',{code:n.lane?'KeyJ':'KeyF'})),Math.max(0,n.time+([0,-143,15,30,0,120,11][i%7])-(performance.now()-timer)))}""")
    p.wait_for_timeout(15770);p.screenshot(path=str(root/'game.png'));p.wait_for_timeout(4600)
    data=p.evaluate("({mode,perfect,miss,points,best,record})");print(data,flush=True)
    assert data['mode']=='end' and data['miss']<=3 and data['perfect']>=10
    p.wait_for_timeout(3000);p.locator('#start').click();p.wait_for_timeout(1100)
    assert p.evaluate("tour===1")
    p.keyboard.press("Escape");assert p.evaluate("mode==='idle'");p.close()
    path=str(p.video.path())
    q=b.new_page(viewport={'width':390,'height':844},has_touch=True)
    q.goto((root/'index.html').as_uri());q.locator('#start').tap();q.locator('#pad0').tap()
    assert q.evaluate("mode==='run' && errors===1 && document.documentElement.scrollWidth<=innerWidth+2")
    q.locator('#mute').tap();q.locator('#clear').tap();assert q.evaluate("mode==='idle'&&!sound")
    assert not failures,failures;b.close()
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',path,'-an','-r','24','-c:v','libx264','-crf','26','-pix_fmt','yuv420p','-movflags','+faststart',str(root/'demo.mp4')],check=True)
print('PASS desktop timed keys, touch, reset, next course, mute, 390px')
