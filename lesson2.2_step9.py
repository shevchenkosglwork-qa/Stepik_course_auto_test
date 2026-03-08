import os
import time
import math
import selenium
from selenium import webdriver
from selenium.webdriver.common.by import By

def calc(x):
    # math.log() — это и есть тот самый ln из задания
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    link = "https://suninjuly.github.io/alert_accept.html"
    browser = webdriver.Chrome()
    browser.get(link)

    button = browser.find_element(By.CSS_SELECTOR, 'button')
    button.click()
    time.sleep(1)


    confirm = browser.switch_to.alert
    confirm.accept()

    x = browser.find_element(By.ID, 'input_value').text
    y = calc(x)

    input1 = browser.find_element(By.ID, 'answer')
    input1.send_keys(y)

    button1 = browser.find_element(By.CSS_SELECTOR, '.btn.btn-primary')
    button1.click()

finally:
    time.sleep(5)
    browser.quit()