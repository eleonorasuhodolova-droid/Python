from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_session_storage_auth():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    # URL платформы
    base_url = "https://gitflic.ru/"

    # Предварительно полученные cookie для пользователей (заполните реальными данными)
    user1_cookies = [
        {"name": "sessionid", "value": "value_for_user1", "domain": "gitflic.ru"},
        # Добавьте остальные cookie при необходимости
    ]

    user2_cookies = [
        {"name": "sessionid", "value": "value_for_user2", "domain": "gitflic.ru"},
        # Добавьте остальные cookie при необходимости
    ]

    try:
        # Шаг 1. Откройте страницу
        driver.get(base_url)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        # Шаги 2–5: работа с пользователем 1
        # Установите cookie пользователя 1
        for cookie in user1_cookies:
            driver.add_cookie(cookie)

        # Обновите страницу
        driver.refresh()
        wait.until(EC.url_contains(base_url))

        # Перейдите на страницу пользователя 1 (предполагается, что после авторизации редирект идёт на профиль)
        user1_profile_url = base_url + "user/ellllleonoraaaaa"
        driver.get(user1_profile_url)
        wait.until(EC.url_contains("user/ellllleonoraaaaa"))

        # Сохраните текущий URL
        user1_current_url = driver.current_url
        print(f"URL пользователя 1: {user1_current_url}")

        # Шаги 6–10: работа с пользователем 2
        # Разлогиньтесь (очистите куки)
        driver.delete_all_cookies()

        # Установите cookie пользователя 2
        for cookie in user2_cookies:
            driver.add_cookie(cookie)

        # Обновите страницу
        driver.refresh()
        wait.until(EC.url_contains(base_url))

        # Перейдите на страницу пользователя 2
        user2_profile_url = base_url + "user/koshka199810"
        driver.get(user2_profile_url)
        wait.until(EC.url_contains("user/koshka199810"))

        # Сохраните текущий URL
        user2_current_url = driver.current_url
        print(f"URL пользователя 2: {user2_current_url}")

        # Шаг 11. Проверьте, что URL различаются
        assert user1_current_url != user2_current_url, (
            f"URL пользователей совпадают: {user1_current_url} == {user2_current_url}"
        )
        print("Тест пройден: URL для разных пользователей различаются.")

    except Exception as e:
        print(f"Произошла ошибка: {e}")
        raise
    finally:
        driver.quit()