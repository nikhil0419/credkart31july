from PageObjects.RegisterPO import Cred_Register
from Utilities.Readproperties import Readconfig


class Test_CredKart:
    url = Readconfig.geturl()

    def test_Register_CredKart(self, setup):
        self.driver = setup
        self.driver.get(self.url)
        self.rg = Cred_Register(self.driver)

        email = self.rg.Generate_Email()

        self.rg.Register()
        self.rg.Enter_name("nikhil")
        self.rg.Enter_email(email)
        self.rg.Enter_password("nik123")
        self.rg.Enter_cnfpassword("nik123")
        self.rg.Submit_Register()
