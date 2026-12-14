"""Run from repo root after installing playwright and Chromium.
Set CHROMIUM_PATH if using a system Chromium instead of Playwright's browser.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import contextlib, http.server, os, threading

ROOT = Path(__file__).resolve().parents[1]
class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw): super().__init__(*a,directory=str(ROOT),**kw)
    def log_message(self,*a): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/'
try:
    with sync_playwright() as p:
        path=os.getenv('CHROMIUM_PATH')
        browser=p.chromium.launch(headless=True, **({'executable_path':path} if path else {}),args=['--no-sandbox'])
        ctx=browser.new_context(viewport={'width':1440,'height':1100},accept_downloads=True)
        page=ctx.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(url);expect(page.locator('h1')).to_have_text('Learn without barriers.')
        if os.getenv('PREVIEW_PATH'):page.screenshot(path=os.environ['PREVIEW_PATH'],full_page=True)
        page.locator('[data-act="lesson:greetings"]').first.click();expect(page.locator('h1')).to_have_text('Greetings and introductions')
        page.locator('[data-act="check"]').click();expect(page.locator('#quizMessage')).to_contain_text('Choose an answer')
        page.locator('[data-act="answer:0:0"]').click();page.locator('[data-act="answer:1:0"]').click();page.locator('[data-act="check"]').click();expect(page.locator('#quizMessage')).to_contain_text('1/2')
        page.locator('[data-act="answer:0:1"]').click();page.locator('[data-act="check"]').click();expect(page.locator('#quizMessage')).to_contain_text('2/2')
        page.locator('#desktopNav [data-act="go:progress"]').click();expect(page.locator('.stat').first).to_contain_text('1/6')
        with page.expect_download() as dl:page.locator('[data-act="export"]').click()
        assert dl.value.suggested_filename=='openlearn-progress.json'
        page.reload();expect(page.locator('.stat').first).to_contain_text('1/6')
        page.locator('#desktopNav [data-act="go:tutor"]').click();page.locator('[data-act="prompt:0"]').click();expect(page.locator('#chatMessages')).to_contain_text('denominator')
        page.locator('#question').fill('<img src=x onerror=alert(1)>');page.locator('#chatForm button').click();expect(page.locator('#chatMessages')).to_contain_text('<img src=x onerror=alert(1)>');assert page.locator('#chatMessages img').count()==0
        page.locator('[data-act="clearChat"]').click();expect(page.locator('#chatMessages .bubble')).to_have_count(1)
        page.locator('#arBtn').click();expect(page.locator('html')).to_have_attribute('dir','rtl');expect(page.locator('h1')).to_have_text('المعلم الذكي')
        page.locator('[data-act="prompt:0"]').click();expect(page.locator('#chatMessages')).to_contain_text('المقام')
        page.locator('#desktopNav [data-act="go:home"]').click();expect(page.locator('h1')).to_have_text('تعلّم بلا حدود.')
        page.reload();expect(page.locator('html')).to_have_attribute('lang','ar');page.locator('#enBtn').click()
        page.evaluate('navigator.serviceWorker.ready');page.wait_for_function('!!navigator.serviceWorker.controller')
        ctx.set_offline(True);page.reload();expect(page.locator('h1')).to_have_text('Learn without barriers.')
        page.locator('#desktopNav [data-act="go:tutor"]').click();page.locator('[data-act="prompt:0"]').click();expect(page.locator('#chatMessages')).to_contain_text('denominator')
        ctx.set_offline(False);page.locator('#desktopNav [data-act="go:progress"]').click();page.on('dialog',lambda d:d.accept());page.locator('[data-act="reset"]').click();expect(page.locator('.stat').first).to_contain_text('0/6')
        page.set_viewport_size({'width':390,'height':844});page.locator('#mobileNav [data-act="go:home"]').click();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.locator('#arBtn').click();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.locator('#mobileNav [data-act="go:tutor"]').click();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.locator('#enBtn').click();page.evaluate("Object.defineProperty(navigator,'gpu',{value:undefined,configurable:true})");page.locator('[data-act="toggleAI"]').click();expect(page.locator('#modelStatus')).to_contain_text('WebGPU is unavailable')
        assert not errors,errors
        browser.close()
        print('PASS: home, quiz validation/scoring, persistence, export/reset, safe text rendering, English/Arabic helper, RTL, offline reload/helper, mobile widths, WebGPU unavailable fallback; no page errors.')
finally:server.shutdown()
