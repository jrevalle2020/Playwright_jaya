from playwright.sync_api import Page,expect
from payfactors.pages.loginpage import LoginPage
from payfactors.pages.dashboard import Dashboard
from payfactors.utils.readingJson import readJsonData
import json
# credetials="payfactors/testData/credentials.json"
# testData=readJsonData(credetials)
# username = testData["username"]
# password = testData["password"]



def test_LoginPage(page:Page,Credentials):


    
    login_page=LoginPage(page)
    Dashboard_page= Dashboard(page)
    login_page.navigateToHomePage("https://pfload.payfactors.com/")

    login_page.enterUserName(Credentials["username"])
    login_page.enterPassword(Credentials["password"])
    login_page.clickLoginButton()
    Dashboard_page.verifyDashboardPage
