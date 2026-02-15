# Selenium workflow.
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
s = Service("C:/Users/ASUS/OneDrive/Desktop/chromedriver.exe")

driver = webdriver.Chrome(service=s)

# navigate to a browser
driver.get("https://www.google.com")

# fetch the search input box using xpath
user_input = driver.find_element(by=By.XPATH, value='/html/body/div[1]/div[3]/form/div[1]/div[1]/div[1]/div[1]/div[2]/textarea')

user_input.send_keys("Campusx")

user_input.send_keys(Keys.ENTER)

time.sleep(2)

link = driver.find_element(by=By.XPATH, value="/html/body/div[3]/div/div[12]/div/div/div[2]/div[2]/div/div/div[1]/div/div/div/div/div/div/div/div/div[1]/div/span/a/h3")

time.sleep(2)
link.click()

time.sleep(2)

link2 = driver.find_element(by=By.XPATH, value="/html/body/div[6]/div[1]/div/div[1]/div/div/div/div[1]/div/div/div[2]/a[1]")

time.sleep(2)
link2.click()
time.sleep(5)

link3 = driver.find_element(by=By.XPATH, value="/html/body/div/div/div[4]/button")

time.sleep(2)

link3.click()
time.sleep(30)