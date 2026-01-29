from playwright.sync_api import Page,expect
#from loginpage import LoginPage

class Dashboard:
    def __init__(self, page: Page):
        self.page = page
        self.dashboardHome = page.get_by_role("link", name="Home")
    
        self.dashboardImage = page.get_by_role("image", name="Payscale")
        self.pricingProject = page.get_by_role("link", name="Pricing projects")

    def verifyDashboardPage(self):
       
        expect(self.page).to_have_url(
            "https://pfload.payfactors.com/client/dashboard"
        )

        # Element visibility validation
        expect(self.dashboardHome).to_be_visible()

        # Attribute validation
        expect(self.dashboardImage).to_have_attribute("alt", "Payscale")



