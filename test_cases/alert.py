import time

from selenium import webdriver
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get("https://demo.automationtesting.in/Alerts.html")
# driver.find_element(By.XPATH,"//button[@class='btn btn-danger']").click()
time.sleep(2)
alert = Alert(driver)
# alert.accept()
# driver.find_element(By.XPATH,"//a[normalize-space()='Alert with OK & Cancel']").click()
# driver.find_element(By.XPATH,"//button[@class='btn btn-primary']").click()
time.sleep(2)
# alert.dismiss()
# alert.accept()
driver.find_element(By.XPATH,"//a[normalize-space()='Alert with Textbox']").click()
driver.find_element(By.XPATH,"//button[@class='btn btn-info']").click()
alert.send_keys("nik")
time.sleep(2)
alert.accept()