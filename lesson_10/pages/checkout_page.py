from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    """Page Object страницы оформления заказа магазина saucedemo."""

    def __init__(self, driver: webdriver.Chrome) -> None:
        """Сохраняет драйвер и создает явное ожидание на 10 секунд."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_form(
            self, first_name: str, last_name: str, zip_code: str
    ) -> None:
        """Заполняет форму: имя, фамилию и почтовый индекс."""
        self.wait.until(
            EC.presence_of_element_located((By.ID, "first-name"))
        ).send_keys(first_name)
        self.driver.find_element(By.ID, "last-name").send_keys(last_name)
        self.driver.find_element(By.ID, "postal-code").send_keys(zip_code)

    def click_continue(self) -> None:
        """Нажимает кнопку Continue и переходит к обзору заказа."""
        self.driver.find_element(By.ID, "continue").click()

    def get_total_amount(self) -> str:
        """Возвращает итоговую сумму заказа с экрана."""
        total_element = self.driver.find_element(
            By.CLASS_NAME, "summary_total_label")
        return total_element.text
