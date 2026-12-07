import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.service import Service


class TestShopPurchase:
    @pytest.fixture(autouse=True)
    def setup(self):
        # Инициализация драйвера Firefox
        self.driver = webdriver.Firefox()
        self.wait = WebDriverWait(self.driver, 10)
        yield
        # Закрытие браузера после теста
        self.driver.quit()

    def test_purchase_flow(self):
        # Шаг 1: Открыть сайт магазина
        self.driver.get("https://www.saucedemo.com/")

        # Шаг 2: Авторизация как standard_user
        username_input = self.wait.until(
            EC.presence_of_element_located((By.ID, "user-name"))
        )
        password_input = self.driver.find_element(By.ID, "password")
        login_button = self.driver.find_element(By.ID, "login-button")

        username_input.send_keys("standard_user")
        password_input.send_keys("secret_sauce")
        login_button.click()

        # Шаг 3: Добавление товаров в корзину
        products_to_add = [
            "Sauce Labs Backpack",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Onesie"
        ]

        for product_name in products_to_add:
            # Находим товар по названию и кнопку «Add to cart»
            product_locator = f"//div[@class='inventory_item' and .//div[text()='{product_name}']]"
            add_to_cart_button = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, f"{product_locator}//button[text()='Add to cart']"))
            )
            add_to_cart_button.click()

        # Шаг 4: Переход в корзину
        cart_link = self.wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
        )
        cart_link.click()

        # Шаг 5: Нажатие Checkout
        checkout_button = self.wait.until(
            EC.element_to_be_clickable((By.ID, "checkout"))
        )
        checkout_button.click()

        # Шаг 6: Заполнение формы данными
        first_name_input = self.wait.until(
            EC.presence_of_element_located((By.ID, "first-name"))
        )
        last_name_input = self.driver.find_element(By.ID, "last-name")
        postal_code_input = self.driver.find_element(By.ID, "postal-code")

        first_name_input.send_keys("Иван")
        last_name_input.send_keys("Петров")
        postal_code_input.send_keys("123456")

        # Шаг 7: Нажатие Continue
        continue_button = self.driver.find_element(By.ID, "continue")
        continue_button.click()

        # Шаг 8: Чтение итоговой стоимости
        total_price_element = self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "summary_total_label"))
        )
        total_price_text = total_price_element.text  # Например: "Total: $58.29"

        # Извлекаем числовую часть и преобразуем в float
        total_price = float(total_price_text.split("$")[1])

        # Шаг 9: Проверка итоговой суммы
        assert total_price == 58.29, f"Ожидаемая сумма $58.29, но получена {total_price}"
