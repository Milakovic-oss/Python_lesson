from selenium import webdriver
from selenium.webdriver.common.by import By


class CartPage:
    """Page Object корзины магазина saucedemo."""

    def __init__(self, driver: webdriver.Chrome) -> None:
        """Сохраняет драйвер браузера в атрибуте объекта."""
        self.driver = driver

    def click_checkout(self) -> None:
        """Нажимает кнопку перехода к оформлению заказа."""
        self.driver.find_element(By.ID, "checkout").click()

    def get_cart_item(self) -> list[str]:
        """Возвращает список названий товаров, лежащих в корзине."""
        items = self.driver.find_elements(By.CLASS_NAME, "inventory_item_name")
        return [item.text for item in items]
