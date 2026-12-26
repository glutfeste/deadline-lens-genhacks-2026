from pathlib import Path
from threading import Thread
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
import os
ROOT=Path(__file__).resolve().parent
handler=partial(SimpleHTTPRequestHandler,directory=str(ROOT))
server=ThreadingHTTPServer(("127.0.0.1",0),handler)
Thread(target=server.serve_forever,daemon=True).start()
url=f"http://127.0.0.1:{server.server_port}/"
checks=[]
def check(condition,description):
    assert condition,description
    checks.append(description)
    print('PASS',description,flush=True)
with sync_playwright() as p:
    browser_path=os.environ.get("CHROMIUM_PATH")
    browser=p.chromium.launch(executable_path=browser_path,headless=True)
    page=browser.new_page(viewport={"width":1440,"height":960},accept_downloads=True)
    errors=[]; external=[]
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request",lambda r: external.append(r.url) if not r.url.startswith(url) and not r.url.startswith("blob:") else None)
    response=page.goto(url)
    check(response.status==200,'actual HTTP app entry point')
    status=page.locator('#status')
    check('EXACT' in status.inner_text() and 'Saturday, January 16, 2027' in status.inner_text(),'default cross-date Seoul conversion')
    page.screenshot(path=str(ROOT/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#download').click()
    exact=Path(d.value.path()).read_text()
    check('DUE:20270115T220000Z' in exact,'real calendar download uses exact UTC')
    page.locator('[data-example=gap]').click()
    check('DST GAP' in status.inner_text() and page.locator('#download').is_disabled(),'gap visibly blocks download')
    page.locator('[data-example=overlap]').click()
    check(page.locator('#variants input').count()==2 and page.locator('#download').is_disabled(),'overlap presents two unselected choices')
    page.screenshot(path=str(ROOT/'overlap.png'),full_page=True)
    page.locator('#variants input').nth(1).check()
    with page.expect_download() as d: page.locator('#download').click()
    check('DUE:20271107T063000Z' in Path(d.value.path()).read_text(),'explicit later instant exported')
    page.locator('[data-example=date]').click()
    check('DATE ONLY' in status.inner_text() and page.locator('#exact-fields').is_hidden(),'date-only visible and fields hidden')
    with page.expect_download() as d: page.locator('#download').click()
    check('DUE;VALUE=DATE:20270201' in Path(d.value.path()).read_text(),'date-only ICS no midnight')
    page.locator('input[value=unknown]').check();page.get_by_role('button',name='Resolve deadline').click()
    check('TIME UNCLEAR' in status.inner_text() and page.locator('#download').is_disabled(),'unclear time cannot export')
    page.locator('[data-example=normal]').click()
    page.locator('#zone').fill('CST');page.get_by_role('button',name='Resolve deadline').click()
    check('CHECK INPUT' in status.inner_text() and page.locator('#download').is_disabled(),'ambiguous zone abbreviation rejected')
    page.locator('[data-example=normal]').click();page.locator('#title').fill('Changed')
    check(page.locator('#download').is_disabled(),'editing invalidates previous result')
    page.get_by_role('button',name='Resolve deadline').click()
    check(page.locator('#download').is_enabled(),'resolution re-enables exact result')
    page.set_viewport_size({"width":390,"height":844});page.screenshot(path=str(ROOT/'mobile.png'),full_page=True)
    check(page.evaluate('document.documentElement.scrollWidth <= innerWidth'),'mobile no horizontal overflow')
    check(page.locator('label[for=date]').count()==1 and page.locator('#status').get_attribute('aria-live')=='polite','labels and status semantics')
    check(not errors,'no page JS errors')
    check(not external,'no external requests')
    browser.close()
server.shutdown()
print(f'{len(checks)} browser checks passed')
