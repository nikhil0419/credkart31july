import time

from selenium.common import NoSuchElementException
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By

from PageObjects.LOGINPO import Cred_Login
from Utilities.Readproperties import Readconfig
from PageObjects.Add_ProductPO import Add_Product
from PageObjects.Check_OutPO import Check_Out


class Test_Add_Product:
    URL = Readconfig.geturl()
    EMAIL = Readconfig.getemail()
    PASSWORD = Readconfig.getpassword()

    def test_Add_Product_03(self, setup):
        self.driver = setup
        self.driver.get(self.URL)
        self.lp = Cred_Login(self.driver)

        self.lp.Login()
        self.lp.Login_Email(self.EMAIL)
        self.lp.Login_Password(self.PASSWORD)
        self.lp.Login_Submit()

        self.ap = Add_Product(self.driver)

        self.ap.Apple_McBook()
        self.ap.Add_to_cart()
        self.ap.Proceed_to_Checkout()

        self.co = Check_Out(self.driver)

        self.co.Enter_FirstName("nikhil")
        self.co.Enter_LastName("abc")
        self.co.Enter_PhoneNo("9865745741")
        self.co.Enter_Address("goregaon mumbai")
        self.co.Enter_ZipCode("440011")
        self.co.DrpD_State()
        self.co.Enter_OwnerName("nikhil")
        self.co.Enter_CVV("257")
        self.co.Enter_CardNumber("4716")
        self.co.Enter_CardNumber("1089")
        self.co.Enter_CardNumber("9971")
        self.co.Enter_CardNumber("6531")
        self.co.Select_Exp_Year()
        self.co.Select_Exp_Month()
        self.co.Click_Continue_CheckOut()
        time.sleep(2)

        try:
            self.driver.find_element(By.XPATH, "//h1[normalize-space()='Thank you.']")
            print("Login Test Case is Passed")
        except NoSuchElementException:
            print("Login Test Case is Failed")
