from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--disable-dev-shm-usage'])
    t=b.new_page(viewport={'width':390,'height':844})
    t.set_default_timeout(7000)
    t.on('response',lambda r: print(r.request.method,r.url,r.status))
    t.goto(os.environ['BASE'])
    def check(word):
        assert word in t.locator('body').inner_text(),t.locator('body').inner_text()
        width=t.locator('body').evaluate('e=>e.scrollWidth')
        print('PASS',word,'layout width',width)
        assert width<=390
    check('Light the harbour')
    t.locator('.lamps button').nth(0).click()
    t.locator('.lamps button').nth(3).click()
    check('All lights on!')
    t.locator('a[href="/ferry"]').click()
    check('Revision 2')
    t.locator('input').fill("0907")
    t.locator('button').click()
    check('09:20')
    check('All lights on')
    t.locator('aside a').click()
    t.locator('button.reset').click()
    check('Light the harbour')
    print('PASS browser round trip')
    b.close()
