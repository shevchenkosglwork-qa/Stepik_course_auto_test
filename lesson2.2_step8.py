import os
import time
import selenium
from selenium import webdriver
from selenium.webdriver.common.by import By
current_dir = os.path.abspath(os.path.dirname(__file__))    # получаем путь к директории текущего исполняемого файла
file_path = os.path.join(current_dir, 'file.txt')           # добавляем к этому пути имя файла

try:
    link = "https://suninjuly.github.io/file_input.html"
    driver = webdriver.Chrome()
    driver.get(link)

    input1 = driver.find_element(By.NAME, 'firstname')
    input1.send_keys("Tom")
    input2 = driver.find_element(By.NAME, 'lastname')
    input2.send_keys("Platch")
    input3 = driver.find_element(By.NAME, 'email')
    input3.send_keys("123@gmail.com")

    file1 = driver.find_element(By.ID, 'file')
    file1.send_keys(file_path)

    button = driver.find_element(By.CSS_SELECTOR, 'button')
    button.click()
finally:
    time.sleep(10)
    driver.quit()