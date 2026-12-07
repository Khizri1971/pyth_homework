import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.login_page import LoginPage


@allure.feature("Оформление заказа")
class TestCheckout:
    """Тесты оформления заказа в интернет-магазине."""

    @pytest.fixture
    def driver(self):
        """Создаёт и закрывает WebDriver для каждого теста."""
        options = Options()
        options.add_experimental_option("prefs", {
            "profile.password_manager_leak_detection": False,
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        })
        # Включаем невидимый режим
        options.add_argument("--headless=new")

        driver = webdriver.Chrome(options=options)
        driver.maximize_window()
        yield driver
        driver.quit()

    @allure.title("Успешное оформление заказа с несколькими товарами")
    @allure.description(
        "Проверяем, что после добавления трёх товаров в корзину "
        "и оформления заказа итоговая сумма соответствует ожидаемой."
    )
    @allure.feature("Оформление заказа")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_checkout_total(self, driver):
        """Тест: проверка итоговой суммы при оформлении заказа."""
        login_page = LoginPage(driver)

        with allure.step("Открыть страницу авторизации"):
            login_page.open()

        with allure.step("Авторизоваться под пользователем standard_user"):
            shop_page = login_page.login("standard_user", "secret_sauce")

        with allure.step("Добавить три товара в корзину"):
            shop_page.add_products_to_cart(
                "Sauce Labs Backpack",
                "Sauce Labs Bolt T-Shirt",
                "Sauce Labs Onesie",
            )

        with allure.step("Перейти в корзину"):
            cart_page = shop_page.open_cart()

        with allure.step("Перейти к оформлению заказа"):
            checkout_page = cart_page.open_checkout()

        with allure.step("Заполнить данные покупателя"):
            checkout_page.fill_customer_info("Иван", "Иванов", "123456")

        with allure.step("Проверить итоговую сумму заказа"):
            total = checkout_page.get_total()
            with allure.step(f"Сравнить фактическую сумму '{total}' с ожидаемой"):
                assert total == "Total: $58.29", (
                    f"Ожидалась сумма 'Total: $58.29', получена '{total}'"
                )
