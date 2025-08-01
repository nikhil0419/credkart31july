
from selenium.webdriver.common.by import By


class Cred_Login:
    Click_Login_XPATH = By.XPATH ,"//a[normalize-space()='Login']"
    Text_Email_XPATH = By.XPATH ,"//input[@id='email']"
    Text_Password_XPATH = By.XPATH,"//input[@id='password']"
    Click_Login_Submit_XPATH = By.XPATH,"//button[@type='submit']"

    def __init__(self,driver):
        self.driver = driver

    def Login(self):
        self.driver.find_element(*Cred_Login.Click_Login_XPATH).click()

    def Login_Email(self,email):
        self.driver.find_element(*Cred_Login.Text_Email_XPATH).send_keys(email)

    def Login_Password(self,password):
        self.driver.find_element(*Cred_Login.Text_Password_XPATH).send_keys(password)

    def Login_Submit(self):
        self.driver.find_element(*Cred_Login.Click_Login_Submit_XPATH).click()
