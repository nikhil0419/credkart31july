from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


class Check_Out:
    Text_Enter_First_name_XPATH = By.XPATH, "//input[@id='first_name']"
    Text_Enter_Last_name_XPATH = By.XPATH, "//input[@id='last_name']"
    Text_Enter_Phone_no_XPATH = By.XPATH, "//input[@id='phone']"
    Text_Enter_Address_XPATH = By.XPATH, "//textarea[@id='address']"
    Text_Enter_Zip_Code_XPATH = By.XPATH, "//input[@id='zip']"
    Dropdown_State_XPATH = By.XPATH, "//select[@id='state']"
    Text_Enter_Owner_XPATH = By.XPATH, "//input[@id='owner']"
    Text_Enter_CVV_XPATH = By.XPATH, "//input[@id='cvv']"
    Text_Enter_Card_No1_XPATH = By.XPATH, "//input[@id='cardNumber']"
    Dropdown_Select_Year_XPATH = By.XPATH, "//select[@id='exp_year']"
    Dropdown_Select_Month_XPATH = By.XPATH, "//select[@id='exp_month']"
    Click_Continue_CheckOut_XPATH = By.XPATH, "//button[@id='confirm-purchase']"

    def __init__(self, driver):
        self.driver = driver

    def Enter_FirstName(self, fn):
        self.driver.find_element(*Check_Out.Text_Enter_First_name_XPATH).send_keys(fn)

    def Enter_LastName(self, ln):
        self.driver.find_element(*Check_Out.Text_Enter_Last_name_XPATH).send_keys(ln)

    def Enter_PhoneNo(self, ph):
        self.driver.find_element(*Check_Out.Text_Enter_Phone_no_XPATH).send_keys(ph)

    def Enter_Address(self, adress):
        self.driver.find_element(*Check_Out.Text_Enter_Address_XPATH).send_keys(adress)

    def Enter_ZipCode(self, zc):
        self.driver.find_element(*Check_Out.Text_Enter_Zip_Code_XPATH).send_keys(zc)

    def DrpD_State(self):
        Select(self.driver.find_element(*Check_Out.Dropdown_State_XPATH)).select_by_visible_text("Pune")

    def Enter_OwnerName(self, on):
        self.driver.find_element(*Check_Out.Text_Enter_Owner_XPATH).send_keys(on)

    def Enter_CVV(self, cvv):
        self.driver.find_element(*Check_Out.Text_Enter_CVV_XPATH).send_keys(cvv)

    def Enter_CardNumber(self, cn):
        self.driver.find_element(*Check_Out.Text_Enter_Card_No1_XPATH).send_keys(cn)

    def Select_Exp_Year(self):
        Select(self.driver.find_element(*Check_Out.Dropdown_Select_Year_XPATH)).select_by_visible_text("2026")

    def Select_Exp_Month(self):
        Select(self.driver.find_element(*Check_Out.Dropdown_Select_Month_XPATH)).select_by_visible_text("June")

    def Click_Continue_CheckOut(self):
        self.driver.find_element(*Check_Out.Click_Continue_CheckOut_XPATH).click()

