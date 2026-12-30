import os,pathlib
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'))
    t=b.new_page(viewport={'width':390,'height':844})
    t.goto(pathlib.Path('Cool-Wren.html').resolve().as_uri())
    assert 'Cool Wren' in t.title()
    links=t.locator('main').evaluate_all('els=>els.map(m=>[m.id,Array.from(m.querySelectorAll(".lamps a"),a=>a.hash)])')
    assert len(links)==16
    for board,actions in links:
        assert len(actions)==5
        for i,a in enumerate(actions):
            assert a=='#b'+str(int(board[1:])^((7<<i)>>1&31))
    for i in [0,3]: t.locator('main:visible .lamps a').nth(i).click(timeout=3000)
    assert t.locator('main:visible h1').inner_text()=='All lights on!'
    t.locator('main:visible a.reset').click(timeout=3000)
    assert t.url.endswith('#b0')
    print('PASS 16 boards, 80 destinations and a two-move win followed by reset')
    b.close()
