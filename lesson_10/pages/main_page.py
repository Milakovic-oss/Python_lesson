from selenium import webdriver
from selenium.webdriver.common.by import By


class MainPage:
    """Page Object каталога товаров магазина saucedemo."""

    def __init__(self, driver: webdriver.Chrome) -> None:
        """Сохраняет драйвер браузера в атрибуте объекта."""
        self.driver = driver

    def add_backpack_to_cart(self) -> None:
        """Добавляет рюкзак в корзину."""
        self.driver.find_element(
            By.ID, "add-to-cart-sauce-labs-backpack"
        ).click()

    def add_t_shirt_to_cart(self) -> None:
        """Добавляет футболку в корзину."""
        self.driver.find_element(
            By.ID, "add-to-cart-sauce-labs-bolt-t-shirt"
        ).click()

    def add_onesie_to_cart(self) -> None:
        """Добавляет боди в корзину."""
        self.driver.find_element(
            By.ID, "add-to-cart-sauce-labs-onesie"
        ).click()

    def get_to_cart(self) -> None:
        """Переходит в корзину по иконке тележки."""
        self.driver.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()
