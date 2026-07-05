from playwright.sync_api import sync_playwright

with sync_playwright().start() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={'width': 1280, 'height': 800})
    page.goto('https://www.tranktechnologies.com/', wait_until='networkidle')
    page.screenshot(path='menu_inspect.png', full_page=True)
    print('Viewport:', page.viewport_size)
    for name in ['Verticals', 'Trading', 'Retail and Ecommerce', 'Healthcare', 'Fintech', 'Custom App']:
        selector = f'//a[text()="{name}"]' if name == 'Verticals' else f'//strong[text()="{name}"]'
        locator = page.locator(selector).first
        print('\n---', name, '---')
        print('count', locator.count())
        if locator.count() > 0:
            print('visible', locator.is_visible())
            print('enabled', locator.is_enabled())
            bbox = locator.bounding_box()
            print('bbox', bbox)
            handle = locator.element_handle()
            if handle:
                info = page.evaluate('el => ({display: window.getComputedStyle(el).display, visibility: window.getComputedStyle(el).visibility, opacity: window.getComputedStyle(el).opacity, pointerEvents: window.getComputedStyle(el).pointerEvents, offsetParent: el.offsetParent && el.offsetParent.tagName})', handle)
                print('css', info)
                print('outerHTML', page.evaluate('el => el.outerHTML', handle)[:800])
    print('\nHeader outerHTML snippet:')
    header = page.locator('header').first
    print(header.inner_html()[:2000])
    browser.close()
