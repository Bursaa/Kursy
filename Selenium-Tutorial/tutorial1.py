from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
"""
brightdata
"""

PATH = 'C:\Program Files (x86)\chromedriver.exe'

service = Service(executable_path=PATH)
driver = webdriver.Chrome(service=service)

driver.get("https://www.google.com/")

button = driver.find_element(By.ID, "L2AGLb")
button.click()

WebDriverWait(driver,5).until(EC.presence_of_element_located((By.CLASS_NAME, "gLFyf")))

input_element = driver.find_element(By.CLASS_NAME, "gLFyf")
input_element.clear()
input_element.send_keys("Filip Brodacz" + Keys.ENTER)

WebDriverWait(driver,5).until(EC.presence_of_element_located((By.PARTIAL_LINK_TEXT, "Filip Brodacz")))

link = driver.find_element(By.PARTIAL_LINK_TEXT, "Filip Brodacz")
link.click()





time.sleep(50)
driver.quit()
