import allure
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@allure.title("Проверка покупки товаров в интернет-магазине")
@allure.description(
    "Тест авторизуется в магазине, добавляет три товара в корзину,"
    "оформляет заказ и проверяет итоговую сумму 58.29"
)
@allure.feature("Магазин")
@allure.severity(allure.severity_level.BLOCKER)
def test_buy_items(driver) -> None:
    """Проверяет путь покупателя: вход, корзина, оформление заказа."""
    with allure.step("Авторизоваться под стандартным пользователем"):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

    with allure.step("Добавить три товара в корзину и открыть корзину"):
        main_page = MainPage(driver)
        main_page.add_backpack_to_cart()
        main_page.add_t_shirt_to_cart()
        main_page.add_onesie_to_cart()
        main_page.get_to_cart()

    with allure.step("Проверить состав корзины и начать оформление"):
        cart_page = CartPage(driver)
        items = cart_page.get_cart_item()
        assert len(items) == 3, "ожидали 3 товара в корзине"
        cart_page.click_checkout()

    with allure.step("Заполнить данные покупателя и нажать Continue"):
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_form("Ирина", "Милакович", "123456")
        checkout_page.click_continue()

    with allure.step("Проверить итоговую сумму заказа"):
        total = checkout_page.get_total_amount()
        assert "58.29" in total, f"Итоговая суммаЖ {total}"
