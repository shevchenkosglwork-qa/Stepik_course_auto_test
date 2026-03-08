from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time


def calc(x, y):
    # Превращаем текст в числа, складываем и возвращаем обратно строку
    return str(int(x) + int(y))


try:
    link = "https://suninjuly.github.io/selects1.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # 1. Получаем текст чисел
    x_element = browser.find_element(By.ID, 'num1').text
    y_element = browser.find_element(By.ID, 'num2').text

    # 2. Считаем сумму
    s = calc(x_element, y_element)
    print(f"Сумма: {s}")  # Полезно для отладки

    # 3. Выбираем значение в выпадающем списке
    select = Select(browser.find_element(By.TAG_NAME, 'select'))
    select.select_by_value(s)  # Без кавычек!

    # 4. Нажимаем кнопку
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

finally:
    time.sleep(10)
    browser.quit()