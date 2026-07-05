from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto('https://www.tranktechnologies.com/', wait_until='networkidle')
    print('vert count', page.locator('(//a[text()="Verticals"])[1]').count())
    print('vert visible', page.locator('(//a[text()="Verticals"])[1]').first.is_visible())
    print('trade count', page.locator('//strong[text()="Trading"]').count())
    print('trade visible', page.locator('//strong[text()="Trading"]').first.is_visible())
    print('retail count', page.locator('//strong[text()="Retail and Ecommerce"]').count())
    print('retail visible', page.locator('//strong[text()="Retail and Ecommerce"]').first.is_visible())
    print('header html', page.locator('header').first.inner_html()[:1000])
    browser.close()