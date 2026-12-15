from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import re

class CheckoutPage:
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    TOTAL_PRICE = (By.CLASS_NAME, "summary_total_label")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def fill_personal_info(self, first_name, last_name, postal_code):
        first_name_field = self.wait.until(
            EC.presence_of_element_located(self.FIRST_NAME_INPUT)
        )
        first_name_field.send_keys(first_name)


        last_name_field = self.wait.until(
            EC.presence_of_element_located(self.LAST_NAME_INPUT)
        )
        last_name_field.send_keys(last_name)

        postal_code_field = self.wait.until(
            EC.presence_of_element_located(self.POSTAL_CODE_INPUT)
        )
        postal_code_field.send_keys(postal_code)

    def click_continue(self):
        continue_button = self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_BUTTON)
        )
        continue_button.click()

    def get_total_price(self):
        total_element = self.wait.until(
            EC.presence_of_element_located(self.TOTAL_PRICE)
        )
        total_text = total_element.text
        match = re.search(r'\$\d+\.\d{2}', total_text)
        if match:
            return match.group()
        else:
            raise ValueError(f"Не удалось извлечь сумму из текста: {total_text}")
