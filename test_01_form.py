import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def browser():
    # Инициализация браузера Edge
    service = Service()
    driver = webdriver.Edge(service=service)
    yield driver
    # Закрытие браузера после теста
    driver.quit()

def test_form_validation(browser):
    # Шаг 1: Открытие страницы
    browser.get("https://bonigarcia.dev/selenium-webdriver-java/data-types.html")

    # Ожидание загрузки формы
    wait = WebDriverWait(browser, 10)
    form_loaded = wait.until(
        EC.presence_of_element_located((By.TAG_NAME, "form"))
    )

    # Шаг 2: Заполнение формы значениями
    browser.find_element(By.NAME, "first-name").send_keys("Иван")
    browser.find_element(By.NAME, "last-name").send_keys("Петров")
    browser.find_element(By.NAME, "address").send_keys("Ленина, 55-3")
    browser.find_element(By.NAME, "e-mail").send_keys("test@skypro.com")
    browser.find_element(By.NAME, "phone").send_keys("+7985899998787")
    # Zip code оставляем пустым
    zip_code_field = browser.find_element(By.NAME, "zip-code")
    zip_code_field.clear()
    browser.find_element(By.NAME, "city").send_keys("Москва")
    browser.find_element(By.NAME, "country").send_keys("Россия")
    browser.find_element(By.NAME, "job-position").send_keys("QA")
    browser.find_element(By.NAME, "company").send_keys("SkyPro")

    # Шаг 3: Нажатие кнопки Submit
    submit_button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_button.click()

    # Ожидание появления сообщений валидации
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "alert")))

    # Переопределение элементов после обновления страницы
    # Ищем <div> с сообщениями валидации, а не поля ввода
    zip_code_alert = browser.find_element(By.ID, "zip-code")  # <div> с ошибкой
    success_alerts = [
        browser.find_element(By.ID, "first-name"),
        browser.find_element(By.ID, "last-name"),
        browser.find_element(By.ID, "address"),
        browser.find_element(By.ID, "e-mail"),
        browser.find_element(By.ID, "phone"),
        browser.find_element(By.ID, "city"),
        browser.find_element(By.ID, "country"),
        browser.find_element(By.ID, "job-position"),
        browser.find_element(By.ID, "company")
    ]

    # Шаг 4: Проверка, что поле Zip code подсвечено красным
    zip_code_class = zip_code_alert.get_attribute("class")
    assert "alert-danger" in zip_code_class, "Поле Zip code должно быть подсвечено красным (класс alert-danger)"


    # Шаг 5: Проверка, что остальные поля подсвечены зелёным
    for alert_element in success_alerts:
        alert_class = alert_element.get_attribute("class")
        assert "alert-success" in alert_class, f"Поле {alert_element.get_attribute('id')} должно быть подсвечено зелёным (класс alert-success)"

