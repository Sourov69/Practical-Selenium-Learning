# Navigating 
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import Select
import time
driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://www.google.com")
# driver.find_element(By.TAG_NAME, 'svg').click()
time.sleep(5)


