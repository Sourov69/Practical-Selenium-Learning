import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

s = Service("C:/Users/ASUS/OneDrive/Desktop/chromedriver.exe")

driver = webdriver.Chrome(service=s)

driver.get("https://www.ajio.com/search/?query=%3Arelevance%3Agenderfilter%3AWomen&text=backpacs&classifier=intent&gridColumns=3&segmentIds=")

time.sleep(3)

# fetching window height of ajio website
old_height = driver.execute_script('return document.body.scrollHeight')

time.sleep(2)


counter = 1
while True:
    
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(2)
    new_height = driver.execute_script('return document.body.scrollHeight')

    print("Counter :", counter)
    counter += 1

    print("Old Height :", old_height)
    print("New_height :", new_height)

    if new_height == old_height:
        break
    old_height = new_height


time.sleep(30)

html = driver.page_source
with open('ajio.html', 'w', encoding='utf-8') as f:
    f.write(html)

