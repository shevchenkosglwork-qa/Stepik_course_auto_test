import os
import time
import math
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver


def calc(x):
    # math.log() — это и есть тот самый ln из задания
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    link = "http://suninjuly.github.io/explicit_wait2.html"
    browser = webdriver.Chrome()
    browser.get(link)

    #price = browser.find_element(By.ID, "price").text
    WebDriverWait(browser, 13).until(
        EC.((By.ID, "price"), "$100")
    )
    #Нажимаем кнопку
    button1 = browser.find_element(By.ID, "book").click()

    browser.execute_script("window.scrollBy(0, 500);")

    x = browser.find_element(By.ID, "input_value").text
    y = calc(x)
    input1 = browser.find_element(By.ID, "answer")
    input1.send_keys(y)

    button2 = browser.find_element(By.ID, "solve").click()

finally:
    time.sleep(15)
    browser.quit()