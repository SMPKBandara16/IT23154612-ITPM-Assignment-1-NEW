from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto('https://www.pixelssuite.com/chat-translator', wait_until='domcontentloaded', timeout=60000)
    try:
        page.wait_for_load_state('networkidle', timeout=10000)
    except Exception:
        pass
    print('title=', page.title())
    print('url=', page.url)
    for sel in ['textarea', 'input', '[contenteditable]']:
        locator = page.locator(sel)
        count = locator.count()
        print('---', sel, count)
        for i in range(count):
            el = locator.nth(i)
            tag = el.evaluate('el => el.tagName')
            typ = el.get_attribute('type') or ''
            ph = el.get_attribute('placeholder') or ''
            try:
                val = el.input_value() if tag in ['TEXTAREA', 'INPUT'] else el.text_content()
            except Exception as e:
                val = f'<error: {e}>'
            print(i, tag, typ, repr(ph), repr(val))
    button_locator = page.locator('button')
    print('button count=', button_locator.count())
    for i in range(button_locator.count()):
        btn = button_locator.nth(i)
        try:
            print('btn', i, repr(btn.inner_text()))
        except Exception as e:
            print('btn', i, '<error>', e)
    browser.close()
