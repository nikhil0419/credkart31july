import random
import string

from selenium.webdriver.common.by import By


class Cred_Register:
    Click_Register_XPATH = By.XPATH, "//a[normalize-space()='Register']"
    Text_Name_XPATH = By.XPATH, "//input[@id='name']"
    Text_Email_XPATH = By.XPATH, "//input[@id='email']"
    Text_Password_XPATH = By.XPATH, "//input[@id='password']"
    Text_CnfPassword_XPATH = By.XPATH, "//input[@id='password-confirm']"
    Click_Submit_Register_XPATH = By.XPATH, "//button[@type='submit']"

    def __init__(self, driver):
        self.driver = driver

    def Register(self):
        self.driver.find_element(*Cred_Register.Click_Register_XPATH).click()

    def Enter_name(self, name):
        self.driver.find_element(*Cred_Register.Text_Name_XPATH).send_keys(name)

    def Enter_email(self, email):
        self.driver.find_element(*Cred_Register.Text_Email_XPATH).send_keys(email)

    def Enter_password(self, password):
        self.driver.find_element(*Cred_Register.Text_Password_XPATH).send_keys(password)

    def Enter_cnfpassword(self, cnfpass):
        self.driver.find_element(*Cred_Register.Text_CnfPassword_XPATH).send_keys(cnfpass)

    def Submit_Register(self):
        self.driver.find_element(*Cred_Register.Click_Submit_Register_XPATH).click()

    def Generate_Email(self):
        username = ''.join(random.choices(string.ascii_lowercase, k=5))
        domain = random.choice(['gmail.com', 'ymail.com', 'outlook.com'])
        return f"{username}@{domain}"
