"""Record an actual browser visit. A pointer overlay exists in the recorder only."""
import os,sys
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--disable-dev-shm-usage','--no-proxy-server'])
    size={'width':1280,'height':800}
    ctx=b.new_context(viewport=size,record_video_dir=sys.argv[1],record_video_size=size)
    p=ctx.new_page()
    p.set_default_timeout(7000)
    p.on("response",lambda r:print(r.status,r.url,r.headers.get('x-wren-connection'),r.headers.get('x-wren-request'),flush=True))
    p.add_init_script("""addEventListener('DOMContentLoaded',()=>{
      let dot=document.createElement('i');
      dot.style.cssText='display:none;position:fixed;width:14px;height:14px;border-radius:50%;border:2px solid white;background:#eb6339;box-shadow:0 2px 5px #0005;pointer-events:none;z-index:99';
      document.body.append(dot);
      addEventListener('mousemove',e=>{dot.style.display='block';dot.style.left=e.clientX-7+'px';dot.style.top=e.clientY-7+'px'});
      addEventListener('mousedown',()=>{dot.style.transform='scale(1.55)'});
      addEventListener('mouseup',()=>{dot.style.transform='scale(1)'})
    })""")
    p.goto('http://127.0.0.1:'+os.getenv('PORT','18089')+'/')
    def click(target,delay):
        p.wait_for_timeout(delay)
        box=target.bounding_box()
        p.mouse.move(box['x']+box['width']*.55,box['y']+box['height']*.5,steps=24)
        p.wait_for_timeout(220)
        p.mouse.down();p.wait_for_timeout(110);p.mouse.up()
        p.wait_for_timeout(350)
    click(p.locator('#pin'),1600)
    p.keyboard.type('0620',delay=200)
    click(p.locator('button.primary'),450)
    p.locator('h2').wait_for()
    click(p.get_by_text('Early bird'),1800)
    p.get_by_text('06:00',exact=True).wait_for()
    click(p.get_by_text('After hours'),1350)
    p.get_by_text('Tomorrow',exact=True).wait_for()
    click(p.get_by_text('Save this sailing'),1500)
    p.locator('.saved').wait_for()
    click(p.get_by_text('Sign out'),2000)
    p.locator('#pin').wait_for()
    p.wait_for_timeout(1100)
    ctx.close();b.close()
