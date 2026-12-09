from selenium.webdriver.common.by import By
from selenium import webdriver


class LoginPage:
    """Page Object страницы авторизации магазина saucedemo."""

    def __init__(self, driver: webdriver.Chrome) -> None:
        """сохраняет драйвер браузера в атрибуте объекта."""
        self.driver = driver

    def open(self) -> None:
        """Открывает главную страницу магазина."""
        self.driver.get("https://www.saucedemo.com/")

    def login(self, username: str, password: str) -> None:
        """Вводит логин и пароль и нажимает кнопку входв."""
        self.driver.find_element(By.ID, "user-name").send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()
