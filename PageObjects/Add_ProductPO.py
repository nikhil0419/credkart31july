from selenium.webdriver.common.by import By


class Add_Product:
    Click_Apple_McBook_XPATH = By.XPATH, "//h3[normalize-space()='Apple Macbook Pro']"
    Click_Add_to_cart_XPATH = By.XPATH, "//input[@value='Add to Cart']"
    Click_continue_shopping_XPATH = By.XPATH, "//a[@class='btn btn-primary btn-lg']"
    Click_Proceed_to_Checkout_XPATH = By.XPATH, "//a[@class='btn btn-success btn-lg']"

    def __init__(self, driver):
        self.driver = driver

    def Apple_McBook(self):
        self.driver.find_element(*Add_Product.Click_Apple_McBook_XPATH).click()

    def Add_to_cart(self):
        self.driver.find_element(*Add_Product.Click_Add_to_cart_XPATH).click()

    def continue_shopping(self):
        self.driver.find_element(*Add_Product.Click_continue_shopping_XPATH).click()

    def Proceed_to_Checkout(self):
        self.driver.find_element(*Add_Product.Click_Proceed_to_Checkout_XPATH).click()