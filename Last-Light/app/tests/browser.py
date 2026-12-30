"""Playwright client only. Run with the Last Light guest listening on loopback."""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
base='http://127.0.0.1:'+os.getenv('PORT','18089')
dest=Path(sys.argv[1]);dest.mkdir(exist_ok=True,parents=True)
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),headless=True,args=['--disable-dev-shm-usage','--no-proxy-server'])
    print('Chromium',browser.version)
    def open_page(width,height):
        p=browser.new_page(viewport={'width':width,'height':height},locale='en-GB')
        p.set_default_timeout(8500)
        p.on('response',lambda r:print(r.status,r.url,r.headers.get('x-wren-connection',''),r.headers.get('x-wren-request',''),flush=True))
        p.on('pageerror',lambda e:print('PAGE ERROR',e))
        p.goto(base+'/')
        return p
    def shot(p,name):
        p.screenshot(path=dest/(name+'.png'),full_page=True)
        assert p.evaluate('document.body.scrollWidth <= innerWidth'),name
    def signin(p,user):
        p.fill('#user',user);p.fill('#pin','0620');p.locator('button.primary').click()
        p.get_by_text('Hello, '+user.title(),exact=True).wait_for()
    m=open_page(1366,850)
    shot(m,'Sign-in')
    signin(m,'mira')
    shot(m,'Sailings')
    assert m.locator('h2').inner_text()=='18:00'
    m.fill('#at','09:07');m.get_by_text('Find ferry').click()
    assert m.locator('h2').inner_text()=='09:20'
    m.get_by_text('Save this sailing').click()
    assert '09:20' in m.locator('.saved').inner_text()
    shot(m,'Saved')
    k=open_page(390,844)
    shot(k,'Mobile-login')
    signin(k,'kai')
    assert not k.locator('.saved').count()
    k.get_by_text('After hours').click()
    k.get_by_text('Save this sailing').click()
    assert 'Tomorrow' in k.locator('.saved').inner_text()
    assert '6 hr 59 min' in k.locator('.wait').inner_text()
    shot(k,'Mobile')
    m.reload()
    assert '09:20' in m.locator('.saved').inner_text()
    m.get_by_text('Last ferry').click()
    m.get_by_text('Replace saved sailing').click()
    assert '23:00' in m.locator('.saved').inner_text()
    m.get_by_text('Remove').click()
    m.get_by_text('Save this sailing').wait_for()
    assert not m.locator('.saved').count()
    m.get_by_text('Sign out').click()
    m.locator('#pin').wait_for()
    k.reload()
    assert 'Tomorrow' in k.locator('.saved').inner_text()
    k.get_by_text('Sign out').click()
    k.locator('#pin').wait_for()
    browser.close()
    print('PASS two isolated browser contexts, time form, save, replace, remove, reload, logout')
