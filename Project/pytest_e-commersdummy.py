from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time
class
opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", value=True)
driver= webdriver.Chrome(opts)
driver.maximize_window()

driver.get("https://www.shoppersstop.com/")
time.sleep(1)

loginbutton = driver.find_element(By.XPATH, "//p[text()='Login']")
loginbutton.click()
time.sleep(2)
log = driver.find_element(By.ID, "Enter your phone number")
log.send_keys("8210676930")
time.sleep(2)
procedure= driver.find_element(By.XPATH, "//button[contains(@class,'inline-flex items-center')]")
procedure.click()
time.sleep(15)
verify_otp = driver.find_element(By.XPATH, "//button[contains(@class,'inline-flex items-center justify-center')]")
verify_otp.click()
time.sleep(2)
men = driver.find_element(By.PARTIAL_LINK_TEXT, "MEN")
men.click()
time.sleep(5)
tshirt= driver.find_element(By.XPATH, "(//img[@class='h-[178px]  rounded-lg md:h-[144px]'])[1]")
driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", tshirt)
time.sleep(3)
tshirt.click()
TOMMY_HILFIGER = driver.find_element(By.XPATH,"//a[@data-testid='product-card'])[1]")
TOMMY_HILFIGER.click()




time.sleep(5)
driver.quit()


