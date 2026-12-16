from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    # Локаторы элементов
    DELAY_INPUT = (By.ID, "delay")
    BUTTON_7 = (By.XPATH, "//span[text()='7']")
    BUTTON_PLUS = (By.XPATH, "//span[text()='+']")
    BUTTON_8 = (By.XPATH, "//span[text()='8']")
    BUTTON_EQUALS = (By.XPATH, "//span[text()='=']")
    RESULT_DISPLAY = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            self.driver, 60
        )  # Увеличенное ожидание для задержки 45 с

    def open(self):
        """Открыть страницу калькулятора."""
        self.driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
        )

    def set_delay(self, seconds):
        """Ввести значение задержки в поле #delay."""
        delay_field = self.wait.until(EC.presence_of_element_located(self.DELAY_INPUT))
        delay_field.clear()
        delay_field.send_keys(seconds)

    def click_button_7(self):
        """Нажать кнопку с цифрой 7."""
        button = self.wait.until(EC.element_to_be_clickable(self.BUTTON_7))
        button.click()

    def click_button_plus(self):
        """Нажать кнопку оператора +."""
        button = self.wait.until(EC.element_to_be_clickable(self.BUTTON_PLUS))
        button.click()

    def click_button_8(self):
        """Нажать кнопку с цифрой 8."""
        button = self.wait.until(EC.element_to_be_clickable(self.BUTTON_8))
        button.click()

    def click_button_equals(self):
        """Нажать кнопку =."""
        button = self.wait.until(EC.element_to_be_clickable(self.BUTTON_EQUALS))
        button.click()

    def get_result(self):
        """Получить текст результата из поля вывода."""
        result_element = self.wait.until(
            EC.text_to_be_present_in_element(self.RESULT_DISPLAY, "15")
        )
        return self.driver.find_element(*self.RESULT_DISPLAY).text
