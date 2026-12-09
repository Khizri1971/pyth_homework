markdown

# pyth_homework

Домашние задания по автоматизации тестирования на Python: создание отчётов в Allure Report.

## Структура проекта

```text
pyth_homework/
├── conftest.py                  # добавляет корень и lesson_10 в sys.path
├── pytest.ini                   # настройки pytest (--alluredir)
├── requirements.txt             # зависимости проекта
├── .gitignore                   # исключает артефакты из Git
├── README.md                    # этот файл
├── lesson_07/
│   ├── conftest.py
│   ├── pages/                   # Page Object'ы калькулятора
│   │   └── calculator_page.py
│   ├── tests/
│   │   └── test_calculator.py   # тест калькулятора
│   └── shop_tests/
│       ├── conftest.py
│       ├── pages/               # Page Object'ы магазина
│       │   ├── cart_page.py
│       │   ├── checkout_page.py
│       │   ├── inventory_page.py
│       │   └── login_page.py
│       └── tests/
│           └── test_purchase.py # тест покупки в магазине
├── lesson_10/
│   ├── __init__.py
│   ├── pages/                   # Page Object'ы урока 10
│   │   ├── __init__.py
│   │   ├── calculator_page.py
│   │   ├── cart_page.py
│   │   ├── checkout_page.py
│   │   ├── inventory_page.py
│   │   └── login_page.py
│   ├── test_checkout/
│   │   └── test_checkout.py     # тест оформления заказа
│   └── tests/
│       ├── __init__.py
│       └── test_calculator.py   # тест медленного калькулятора
├── allure-results/              # JSON-результаты прогона (не коммитится)
└── allure-report/               # HTML-отчёт Allure (не коммитится)