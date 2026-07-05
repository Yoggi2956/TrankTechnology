class vertical:
    def __init__(self,page):
        self.page=page
        self.ver=page.locator('(//a[text()="Verticals"])[1]')

        
        self.Trade=page.locator('//strong[text()="Trading"]')
        self.RAE=page.locator('//strong[text()="Retail and Ecommerce"]')
        self.Health_link = page.locator('//strong[text()="Healthcare"]')
        self.Fintech_link = page.locator('//strong[text()="Fintech"]')
        self.CustomApp_link = page.locator('//strong[text()="Custom App"]')

        # Trading
        self.ST=page.locator('(//a[text()="Stock Trading"])[1]')
        self.AT=page.locator('//a[text()="Algo Trading"]')
        self.PT=page.locator('//a[text()="Paper Trading"]')
        self.CT=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
        self.CFD=page.locator('(//a[text()="CFD Trading"])[1]')
        self.WPT=page.locator('(//a[text()="Web Portal Trading"])[1]')
        self.TAD=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')

        # Retail & Ecomm
        self.EWD=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[2]')
        self.EAD=page.locator('//a[text()="eCommerce App Development"]')

        # Healthcare
        self.DN=page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
        self.HTA=page.locator('(//a[text()="Health tracking App"])[1]')

        # Fintech
        self.PSD=page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
        self.CR=page.locator('(//a[text()="Crypto"])[1]')
        
        # CustomApp
        self.DAD=page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')
        self.CRMD=page.locator('(//a[text()="CRM Development"])[1]')
        self.HRMD=page.locator('(//a[text()="HRM Development"])[1]')
        self.ERP=page.locator('(//a[text()="ERP App Development"])[1]')
        self.TRV=page.locator('(//a[text()="Travel"])[1]')
        self.ELE=page.locator('(//a[text()="E-Learning"])[1]')
        self.DAT=page.locator('(//a[text()="Dating App Development"])[1]')
        self.RE=page.locator('(//a[text()="Real Estate"])[1]')
        self.CDU=page.locator('(//a[text()="CRM Development USA"])[1]')
        

    def trading(self):
        self.Trading_list=[self.ST,self.AT,self.PT,self.CT,self.CFD,self.WPT,self.TAD]

        for i in self.Trading_list:
            self.ver.hover()
            self.Trade.hover()
            i.click()
            self.page.wait_for_load_state(state="load")
            self.page.go_back()
            self.page.wait_for_load_state(state="load")

    def RetailAndEcomm(self):
        self.RetailAndEcomm_list=[self.EWD,self.EAD]

        for i in self.RetailAndEcomm_list:
            self.ver.hover()
            self.RAE.hover()
            i.click()
            self.page.wait_for_load_state(state="load")
            self.page.go_back()
            self.page.wait_for_load_state(state="load")

    def Health(self):
        self.Health_list=[self.DN,self.HTA]

        for i in self.Health_list:
            self.ver.hover()
            self.Health_link.hover()
            i.click()
            self.page.wait_for_load_state(state="load")
            self.page.go_back()
            self.page.wait_for_load_state(state="load")

    def Fintech(self):
        self.Fintech_list=[self.PSD,self.CR]

        for i in self.Fintech_list:
            self.ver.hover()
            self.Fintech_link.hover()
            i.click()
            self.page.wait_for_load_state(state="load")
            self.page.go_back()
            self.page.wait_for_load_state(state="load")

    def CustomerApp(self):
        self.CustomerApp_list=[self.DAD,self.CRMD,self.HRMD,self.ERP,self.TRV,self.ELE,self.DAT,self.RE,self.CDU]

        for i in self.CustomerApp_list:
            self.ver.hover()
            self.CustomApp_link.hover()
            self.page.wait_for_load_state(state="load")
            i.scroll_into_view_if_needed()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
            self.page.wait_for_load_state("load")
           
