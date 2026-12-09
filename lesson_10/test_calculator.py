import allure
from pages.calculator_page import CalculatorPage


@allure.title("Проверка сложения двух чисел на калькуляторе")
@allure.description(
    "Тест задает задержку вычисления 45 секундб складывает 7 и 8"
    "и проверяет, что на экране появится 15"
)
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.CRITICAL)
def test_calculator(driver) -> None:
    """Проверяет, что калькулятор складывает 7 и 8 и получает 15."""
    with allure.step("Открыть страницу калькулятора"):
        calc_page = CalculatorPage(driver)
        calc_page.open()

    with allure.step("Задать задержку вычсиления 45 секунд"):
        calc_page.set_delay(45)

    with allure.step("Вычислить 7 + 8"):
        calc_page.click_button("7")
        calc_page.click_button("+")
        calc_page.click_button("8")
        calc_page.click_button("=")

    with allure.step("Дождаться результата и проверить, что это 15"):
        actual_result = calc_page.wait_for_result("15")
        assert actual_result == "15", f"Ожидали 15, получили {actual_result}"
