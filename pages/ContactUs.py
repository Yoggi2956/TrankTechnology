class ContactUs():
    def __init__(self, page):
        self.page = page
        self.contact_us_link = page.locator('(//a[text()="Contact us"])[1]')

    def ContactUs(self):
        self.contact_us_link.click()
        self.page.wait_for_load_state(state="load")
        self.page.go_back()
        self.page.wait_for_load_state(state="load")
