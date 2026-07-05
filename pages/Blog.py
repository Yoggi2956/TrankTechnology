class Blog():
    def __init__(self, page):
        self.page = page
        self.blog_link = page.locator('(//a[text()="Blog"])[1]')

    def Blog(self):
        self.blog_link.click()
        self.page.wait_for_load_state(state="load")
        self.page.go_back()
        self.page.wait_for_load_state(state="load")
