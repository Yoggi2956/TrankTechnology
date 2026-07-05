class Portfolio():
    def __init__(self, page):
        self.page = page
        self.portfolio_link = page.locator('(//a[text()="Portfolio"])[1]')

    def Portfolio(self):
        self.portfolio_link.click()
        self.page.wait_for_load_state(state="load")
        self.page.go_back()
        self.page.wait_for_load_state(state="load")
