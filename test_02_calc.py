import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_slow_calculator(browser):
    # Шаг 1: Открыть страницу
    browser.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

    # Шаг 2: В поле ввода #delay ввести значение 45
    delay_input = WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#delay"))
    )
    delay_input.clear()
    delay_input.send_keys("45")

    # Шаг 3: Нажать на кнопки 7, +, 8, =
    # Кнопка 7
    browser.find_element(By.XPATH, "//span[text()='7']").click()
    # Кнопка +
    browser.find_element(By.XPATH, "//span[text()='+']").click()
    # Кнопка 8
    browser.find_element(By.XPATH, "//span[text()='8']").click()
    # Кнопка =
    browser.find_element(By.XPATH, "//span[text()='=']").click()

    # Шаг 4: Проверить, что в окне отобразится результат 15 через 45 секунд
    result_element = WebDriverWait(browser, 46).until(  # ждём чуть дольше задержки
        EC.text_to_be_present_in_element((By.CSS_SELECTOR, ".screen"), "15")
    )

    # Дополнительная проверка значения
    assert browser.find_element(By.CSS_SELECTOR, ".screen").text == "15", (
        f"Ожидаемый результат: 15, фактический: {browser.find_element(By.CSS_SELECTOR, '.screen').text}"
    )
