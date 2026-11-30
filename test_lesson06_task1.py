from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_dynamic_loading():
    driver = webdriver.Chrome()

    # 1. Откройте страницу https://the-internet.herokuapp.com/dynamic_loading/2
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")

    # 2. Найдите и нажмите на кнопку "Start"
    start_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#start button"))
    )
    start_button.click()

    # 3. Дождитесь появления текста "Hello World!"
    hello_world_text = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((By.ID, "finish"))
    )

    # 4. Сделайте скриншот страницы
    driver.save_screenshot("dynamic_loading_screenshot.png")

    # 5. Проверьте, что появившийся текст равен "Hello World!"
    assert hello_world_text.text == "Hello World!", f"Ожидаемый текст 'Hello World!', но получен: '{hello_world_text.text}'"

    driver.quit()