
from playwright.sync_api import Page,expect
class LoginPage():
      def __init__(self,page: Page):
            self.page=page
            self.workEmail=page.locator("#Username")
            self.password=page.locator("#password")
            self.loginButton=page.locator("#Login")
            self.homePageLogo=page.locator(".hybrid-logo my-3")

      def navigateToHomePage(self,url):
            self.page.goto(url)
            expect (self.homePageLogo).to_be_visible

      def  enterUserName(self,emailValue):
            self.workEmail.fill(emailValue)

      def  enterPassword(self,passwordValue):
            expect(self.password).to_be_visible()
            self.password.fill(passwordValue)
      def  clickLoginButton(self):
            self.loginButton.click()
