from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    """Page Object страницы медленного калькулятора."""

    URL = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"

    DELAY_INPUT = (By.CSS_SELECTOR, "#delay")
    SCREEN = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # --- Действия ---
    def open(self):
        self.driver.get(self.URL)
        return self

    def set_delay(self, seconds: str):
        field = self.wait.until(EC.presence_of_element_located(self.DELAY_INPUT))
        field.clear()
        field.send_keys(seconds)
        return self

    def press(self, *labels: str):
        """Нажимает кнопки калькулятора по их подписям в указанном порядке."""
        for label in labels:
            button = (By.XPATH, f"//span[text()='{label}']")
            self.wait.until(EC.element_to_be_clickable(button)).click()
        return self

    # --- Проверки / чтение состояния ---
    def get_screen_text(self) -> str:
        return self.wait.until(
            EC.visibility_of_element_located(self.SCREEN)
        ).text.strip()

    def wait_for_result(self, expected: str, timeout: int = 50) -> bool:
        """Ждёт, пока на экране появится ожидаемый результат."""
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: self.get_screen_text() == expected
            )
            return True
        except Exception:
            return False
