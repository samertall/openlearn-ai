"""Exercise the core UI from injected local HTML when browser navigation is restricted.
Storage is a test double; this test does not verify real-origin persistence, deployment,
service-worker caching or model downloads/inference. Run full smoke.py on a normal host.
"""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright, expect
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'index.html').read_text()
with sync_playwright() as p:
    executable=os.getenv('CHROMIUM_PATH')
    b=p.chromium.launch(headless=True,**({'executable_path':executable} if executable else {}),args=['--no-sandbox'])
    c=b.new_context(viewport={'width':1440,'height':1100})
    page=c.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.evaluate("""Object.defineProperty(window,'localStorage',{configurable:true,value:{_s:{},getItem(k){return this._s[k]??null},setItem(k,v){this._s[k]=String(v)},removeItem(k){delete this._s[k]}}})""")
    page.set_content(html,wait_until='domcontentloaded');expect(page.locator('h1')).to_have_text('Learn without barriers.')
    if os.getenv('PREVIEW_PATH'):page.screenshot(path=os.environ['PREVIEW_PATH'],full_page=True)
    page.locator('[data-act="lesson:greetings"]').first.click();expect(page.locator('h1')).to_have_text('Greetings and introductions')
    page.locator('[data-act="check"]').click();expect(page.locator('#quizMessage')).to_contain_text('Choose an answer')
    page.locator('[data-act="answer:0:0"]').click();page.locator('[data-act="answer:1:0"]').click();page.locator('[data-act="check"]').click();expect(page.locator('#quizMessage')).to_contain_text('1/2')
    page.locator('[data-act="answer:0:1"]').click();page.locator('[data-act="check"]').click();expect(page.locator('#quizMessage')).to_contain_text('2/2')
    page.locator('#desktopNav [data-act="go:progress"]').click();expect(page.locator('.stat').first).to_contain_text('1/6')
    assert page.evaluate("JSON.parse(localStorage.getItem('openlearn-ai-v1')).results.greetings.best")==2
    page.locator('#desktopNav [data-act="go:tutor"]').click();page.locator('[data-act="prompt:0"]').click();expect(page.locator('#chatMessages')).to_contain_text('denominator')
    page.locator('#question').fill('<img src=x onerror=alert(1)>');page.locator('#chatForm button').click();expect(page.locator('#chatMessages')).to_contain_text('<img src=x onerror=alert(1)>');assert page.locator('#chatMessages img').count()==0
    page.locator('[data-act="clearChat"]').click();expect(page.locator('#chatMessages .bubble')).to_have_count(1)
    page.locator('#arBtn').click();expect(page.locator('html')).to_have_attribute('dir','rtl');expect(page.locator('h1')).to_have_text('المعلم الذكي')
    page.locator('[data-act="prompt:0"]').click();expect(page.locator('#chatMessages')).to_contain_text('المقام')
    page.locator('#desktopNav [data-act="go:home"]').click();expect(page.locator('h1')).to_have_text('تعلّم بلا حدود.')
    if os.getenv('AR_PREVIEW_PATH'):page.screenshot(path=os.environ['AR_PREVIEW_PATH'],full_page=True)
    page.locator('#enBtn').click();page.locator('#desktopNav [data-act="go:progress"]').click();page.on('dialog',lambda d:d.accept());page.locator('[data-act="reset"]').click();expect(page.locator('.stat').first).to_contain_text('0/6')
    page.set_viewport_size({'width':390,'height':844});page.locator('#mobileNav [data-act="go:home"]').click();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    if os.getenv('MOBILE_PREVIEW_PATH'):page.screenshot(path=os.environ['MOBILE_PREVIEW_PATH'],full_page=True)
    page.locator('#arBtn').click();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.locator('#mobileNav [data-act="go:tutor"]').click();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.locator('#enBtn').click();page.evaluate("Object.defineProperty(navigator,'gpu',{value:undefined,configurable:true})");page.locator('[data-act="toggleAI"]').click();expect(page.locator('#modelStatus')).to_contain_text('WebGPU is unavailable')
    assert not errors,errors
    print('PASS: home, quiz validation/scoring, progress, mocked storage serialization/reset, safe chat rendering, English/Arabic helper, RTL, mobile width, unavailable-WebGPU fallback. No page errors.')
    b.close()
