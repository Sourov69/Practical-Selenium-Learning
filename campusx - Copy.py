# Selenium Workflow


from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

s = Service("C:/Users/ASUS/OneDrive/Desktop/chromedriver.exe")
driver = webdriver.Chrome(service=s)

# Navigate to a website
driver.get("https://www.google.com")

# Keep the browser open for 10 seconds
time.sleep(2)

#fetch the search input box using xpath

user_input = driver.find_element(by=By.XPATH, value='/html/body/div[1]/div[3]/form/div[1]/div[1]/div[1]/div[1]/div[2]/textarea')
user_input.send_keys('Campusx')

time.sleep(2)

user_input.send_keys(Keys.ENTER)

time.sleep(2)
link = driver.find_element(by=By.XPATH, value="/html/body/div[3]/div/div[12]/div/div/div[2]/div[2]/div/div/div[1]/div/div/div/div/div/div/div/div/div[1]/div/span/a")
time.sleep(3)

link.click()

time.sleep(3)

link2 = driver.find_element(by=By.XPATH, value="/html/body/div[1]/header/section[2]/a[1]")
time.sleep(3)
link.click()

time.sleep(60)

# # Close the browser
# # driver.quit()


