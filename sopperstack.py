from selenium import webdriver
from selenium.webdriver.common.by import By
import time

opts= webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver = webdriver.Chrome(opts)
driver.maximize_window()
#website
driver.get("https://shoppersstack.com/")
time.sleep(1)
driver.find_element(By.CLASS_NAME, "class='navbar_Loginbutton__O9-64'").click()
# ankesh