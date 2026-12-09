from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver


class CalculatorPage:
    """Page Object страницы калькулятора с сайта bonigarcia.dev."""

    def __init__(self, driver: webdriver.Chrome) -> None:
        """Сохраняет драйвер и создает явное ожидание на 50 секунд."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 50)

    def open(self) -> None:
        """Открывает страницу калькулятора."""
        self.driver.get("https://bonigarcia.dev/"
                        "selenium-webdriver-java/slow-calculator.html")

    def set_delay(self, value: int) -> None:
        """ВВодит задержку вычисления в поле Delay (в секундах)."""
        delay_input = self.driver.find_element(By.ID, "delay")
        delay_input.clear()
        delay_input.send_keys(str(value))

    def click_button(self, button_text: str) -> None:
        """Нажимает кнопку калькулятора с переданным текстом."""
        locator = (By.XPATH, f"//span[text()='{button_text}']")
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def get_result(self) -> str:
        """Получение текущего текста с экрана калькулятора"""
        return self.driver.find_element(By.CSS_SELECTOR, ".screen").text

    def wait_for_result(self, expected_text: str, timeout: int = 60) -> str:
        """Ожидание появления текста на экране"""
        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, ".screen"), expected_text)
        )
        return self.driver.find_element(By.CSS_SELECTOR, ".screen").text
