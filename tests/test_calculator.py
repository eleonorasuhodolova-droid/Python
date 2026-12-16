import pytest
from selenium import webdriver
from pages.calculator_page import CalculatorPage  # Исправленный импорт


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


def test_calculator_with_delay(driver):
    calculator_page = CalculatorPage(driver)
    calculator_page.open()
    calculator_page.set_delay("45")
    calculator_page.click_button_7()
    calculator_page.click_button_plus()
    calculator_page.click_button_8()
    calculator_page.click_button_equals()
    result = calculator_page.get_result()
    assert result == "15", f"Ожидаемый результат 15, но получен {result}"
