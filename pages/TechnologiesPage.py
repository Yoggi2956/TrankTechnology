class Technologies:
    def __init__(self,page):
        self.page=page
        self.tech=page.locator('(//a[text()="Technologies"])[1]')


        self.ECD=page.locator('//strong[text()="eCommerce Development"]')
        self.MAD=page.locator('//strong[text()="Mobile App Development"]')
        self.AI_link=page.locator('//strong[text()="Artificial Intelligence"]')
        
# Ecomm Development

        self.MD=page.locator('//a[text()="Magento Development"]')
        self.OD=page.locator('(//a[text()="Opencart Development"])[1]')
        self.CD=page.locator('(//a[text()="Codeigniter Development"])[1]')
        self.WD=page.locator('(//a[text()="WordPress Development"])[1]')
        self.BC=page.locator('(//a[text()="Big Commerce"])[1]')
        self.SD=page.locator('(//a[text()="Shopify Development"])[1]')
        self.CCD=page.locator('(//a[text()="CS-Cart Development"])[1]')
        self.NJD=page.locator('(//a[text()="Node JS Development"])[1]')
        self.NC=page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
        self.WC=page.locator('(//a[text()="Woo Commerce"])[1]')
        self.LD=page.locator('(//a[text()="Laravel Development"])[1]')
        self.PD=page.locator('(//a[text()="Prestashop Development"])[1]')
        self.DD=page.locator('(//a[text()="Drupal Development"])[1]')
        self.WID=page.locator('(//a[text()="Wix Development"])[1]')
        self.JD=page.locator('(//a[text()="Joomla Development"])[1]')
        self.RJD=page.locator('(//a[text()="React JS Development"])[1]')
        self.EJD=page.locator('(//a[text()="Express JS Development"])[1]')

        

# Mobile App Development 
        self.RMD=page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
        self.EMD=page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
        self.XMD=page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')
        self.KMD=page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
        self.FMD=page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
        self.IAD=page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')
        self.SMD=page.locator('(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')
        self.ABD=page.locator('(//a[@href="https://www.tranktechnologies.com/appointment-booking-development"])[1]')


    def EcommDev(self):
        self.Ecomm_list=[self.MD,self.OD,self.CD,self.WD,self.BC,self.SD,self.CCD,self.NJD,self.NC,self.WC,self.LD,self.PD,self.DD,self.WID,self.JD,self.RJD,self.EJD]
        
        for i in self.Ecomm_list:
            self.tech.hover()
            self.ECD.hover()
            i.click()
            self.page.wait_for_load_state(state="load")
            self.page.go_back()
            self.page.wait_for_load_state(state="load")

    def MobileAppDev(self):
        self.MobileAppDev_list=[self.RMD,self.EMD,self.XMD,self.KMD,self.FMD,self.IAD,self.SMD,self.ABD]

        for i in self.MobileAppDev_list:
            self.tech.hover()
            self.MAD.hover()
            i.click()
            self.page.wait_for_load_state(state="load")
            self.page.go_back()
            self.page.wait_for_load_state(state="load")

    def AI(self):
     
        self.tech.hover()
        self.AI_link.hover()
        self.AI_link.click()
        self.page.wait_for_load_state(state="load")
        self.page.go_back()
        self.page.wait_for_load_state(state="load")
