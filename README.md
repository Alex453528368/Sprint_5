# Sprint_5: UI-автотесты для сервиса "Доска"

## Описание
Автотесты на Selenium для регистрации, авторизации, выхода и создания объявлений. Python + pytest, Chrome.

## Запуск
1. Установите ChromeDriver.
2. `pip install -r requirements.txt`.
3. `pytest tests/ -v`.

## Проект
Проект содержит автотесты пользовательского интерфейса сервиса объявлений  
`https://qa-desk.stand.praktikum-services.ru`
Тесты написаны на **Python** с использованием **pytest** и **Selenium WebDriver**.

## Стек технологий
- Python 3.13
- pytest
- Selenium WebDriver
- Google Chrome


## Структура проекта
Sprint_5/
├── locators/
│   ├── **init**.py
│   └── locators.py        # Все локаторы и тестовые константы
├── tests/
│   ├── test_registration.py   # Тесты регистрации пользователя
│   ├── test_login.py          # Тесты логина пользователя
│   ├── test_logout.py         # Тесты логаута пользователя
│   └── test_create_ad.py      # Тесты создания объявления
├── conftest.py                # Фикстуры pytest
├── README.md
└── .gitignore

# Sprint_5
