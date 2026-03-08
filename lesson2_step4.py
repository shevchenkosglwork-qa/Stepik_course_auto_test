from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

try:
    link = "https://suninjuly.github.io/math.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # Находим число
    x_element = browser.find_element(By.ID, 'input_value')
    x = x_element.text
    # Считаем значение
    y = calc(x)
    # Вставляем в поле
    input1 = browser.find_element(By.CSS_SELECTOR, 'input')
    input1.send_keys(y)
    # Заполняем чек-бокс
    option1 = browser.find_element(By.ID, 'robotCheckbox')
    option1.click()

    option2 = browser.find_element(By.ID, 'robotsRule')
    option2.click()

    button = browser.find_element(By.CSS_SELECTOR, '.btn.btn-default')
    button.click()


    # Проверяем, что смогли зарегистрироваться
    # ждем загрузки страницы
    time.sleep(1)


finally:
    # ожидание чтобы визуально оценить результаты прохождения скрипта
    time.sleep(10)
    # закрываем браузер после всех манипуляций
    browser.quit()