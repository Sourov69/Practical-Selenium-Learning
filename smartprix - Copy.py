

import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


s = Service("C:/Users/ASUS/OneDrive/Desktop/chromedriver.exe")
driver = webdriver.Chrome(service=s)
time.sleep(2)
# driver.get("https://www.smartprix.com/mobiles/exclude_out_of_stock-exclude_upcoming-stock")

driver.get("https://www.smartprix.com/")
time.sleep(2)
# driver.find_element(by=By.XPATH, value='/html/body/div[1]/nav/ul/li[1]/a').click()

WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/nav/ul/li[1]/a'))).click()
time.sleep(30)
# driver.find_element(by=By.XPATH, value='/html/body/div[1]/main/aside/div/div[5]/div[2]/label[4]/input').click()

# time.sleep(30)
# driver.find_element(by=By.XPATH, value="/html/body/div[1]/main/div[1]/div[2]/div[3]").click()
# driver.find_element(by=By.XPATH, value='//*[@id="app"]/main/div[1]/div[2]/div[3]').click()

# time.sleep(5)

# old_height = driver.execute_script('return document.body.scrollHeight')
# while True:
#     driver.find_element(by=By.XPATH, value="/html/body/div[1]/main/div[1]/div[2]/div[3]").click()
#     time.sleep(1)
#     new_height = driver.execute_script('return document.body.scrollHeight')

#     print("Old_height", old_height)
#     print("New_height", new_height)
#     if new_height == old_height:
#         break
#     old_height = new_height




