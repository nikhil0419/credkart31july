from PageObjects.LOGINPO import Cred_Login
from Utilities.Readproperties import Readconfig


class Test_Login():
    url = Readconfig.geturl()
    email = Readconfig.getemail()
    password = Readconfig.getpassword()

    def test_login_01(self, setup):
        self.driver = setup
        self.cl = Cred_Login(self.driver)
        self.driver.get(self.url)

        self.cl.Login()
        self.cl.Login_Email(self.email)
        self.cl.Login_Password(self.password)
        self.cl.Login_Submit()
