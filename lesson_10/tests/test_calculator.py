import allure
import pytest
from selenium import webdriver

from pages.calculator_page import CalculatorPage


@allure.feature("Медленный калькулятор")
class TestCalculator:
    """Тесты страницы медленного калькулятора."""

    @pytest.fixture
    def driver(self):
        """Создаёт и закрывает WebDriver для каждого теста."""
        driver = webdriver.Chrome()
        driver.maximize_window()
        yield driver
        driver.quit()

    @allure.title("Проверка работы калькулятора с задержкой 45 секунд")
    @allure.description(
        "Проверяем, что при задержке 45 секунд калькулятор корректно "
        "вычисляет сумму 7 + 8 и отображает результат 15 на экране."
    )
    @allure.severity(allure.severity_level.CRITICAL)
    def test_slow_calculator(self, driver):
        """Тест: проверка результата вычисления при заданной задержке."""
        calculator_page = CalculatorPage(driver)

        with allure.step("Открыть страницу медленного калькулятора"):
            calculator_page.open()

        with allure.step("Установить задержку 45 секунд"):
            calculator_page.set_delay("45")

        with allure.step("Нажать последовательность кнопок: 7, +, 8, ="):
            calculator_page.press("7", "+", "8", "=")

        with allure.step("Дождаться отображения результата '15' на экране"):
            result_displayed = calculator_page.wait_for_result("15", timeout=50)
            assert result_displayed, "Результат '15' не появился на экране"

        with allure.step("Проверить итоговое значение на экране"):
            screen_text = calculator_page.get_screen_text()
            with allure.step(
                    f"Сравнить фактический результат '{screen_text}' с ожидаемым '15'"
            ):
                assert screen_text == "15", (
                    f"Ожидался результат '15', получен '{screen_text}'"
                )
