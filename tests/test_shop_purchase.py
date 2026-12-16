import pytest
from selenium import webdriver
from pages.login_page import LoginPage
from pages.main_shop_page import MainShopPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


def test_shop_purchase(driver):
    # Открываем сайт магазина
    login_page = LoginPage(driver)
    login_page.open()

    # Авторизуемся как пользователь standard_user
    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")
    login_page.click_login()

    # Добавляем товары в корзину
    main_shop_page = MainShopPage(driver)
    main_shop_page.add_backpack_to_cart()
    main_shop_page.add_bolt_shirt_to_cart()
    main_shop_page.add_onesie_to_cart()

    # Переходим в корзину
    main_shop_page.go_to_cart()

    # Нажимаем кнопку Checkout
    cart_page = CartPage(driver)
    cart_page.click_checkout()

    # Заполняем форму своими данными
    checkout_page = CheckoutPage(driver)
    checkout_page.fill_personal_info("Иван", "Иванов", "123456")
    checkout_page.click_continue()

    # Получаем итоговую стоимость
    total_price = checkout_page.get_total_price()

    # Проверяем, что итоговая сумма равна $58.29
    assert total_price == "$58.29", f"Ожидаемая сумма $58.29, но получена {total_price}"
