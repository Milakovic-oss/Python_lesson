# ДЗ: Page Object + документация + Allure

Автотесты на Selenium + pytest для учебных сайтов:
- магазин https://www.saucedemo.com/ (покупка трёх товаров),
- калькулятор https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html

## Структура

- `pages/` — Page Object'ы (Login, Main, Cart, Checkout, Calculator),
- `test_shop.py` — тест покупки товаров,
- `test_calculator.py` — тест сложения чисел,
- конфигурация запуска — `conftest.py` и `driver_faktory.py` в корне проекта.

У каждого класса и метода страниц есть docstring,
у всех параметров (кроме self) и результатов указаны типы.

## Установка

    python -m pip install -r requirements.txt

## Запуск тестов (из корня проекта)

    python -m pytest lesson_10 -v

## Отчёт Allure

Результаты сохраняются в папку allure-results (в .gitignore).
Посмотреть отчёт:

    allure serve allure-results