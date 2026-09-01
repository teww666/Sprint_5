# Sprint_5 — UI-автотесты Stellar Burgers

Автоматизированные UI-тесты для веб-приложения [Stellar Burgers](https://stellarburgers.education-services.ru/) — сервиса для заказа космических бургеров.

## Стек

- Python 3
- Selenium WebDriver
- pytest
- Google Chrome

## Структура проекта

```
Sprint_5/
├── conftest.py      # фикстуры (драйвер, тестовые данные)
├── data.py          # статические тестовые данные
├── generators.py    # генераторы логина и пароля
├── helpers.py       # вспомогательные шаги (открытие страниц, регистрация, вход)
├── locators.py      # локаторы UI-элементов с комментариями
├── requirements.txt
├── tests/
│   ├── test_registration.py   # тесты регистрации
│   ├── test_login.py          # тесты входа в аккаунт
│   ├── test_personal_account.py  # личный кабинет и выход
│   └── test_constructor.py    # навигация по конструктору
└── README.md
```

## Установка

```bash
pip install -r requirements.txt
```

## Запуск тестов

```bash
pytest tests/ -v
```

Запуск в Chrome (по умолчанию):

```bash
pytest tests/ -v --browser=chrome
```

Запуск в Firefox:

```bash
pytest tests/ -v --browser=firefox
```

## Покрытие

- **Регистрация** — успешная регистрация и ошибка при коротком пароле
- **Вход** — через кнопку «Войти в аккаунт», «Личный кабинет», форму регистрации и форму восстановления пароля
- **Личный кабинет** — переход в кабинет, возврат в конструктор по логотипу и кнопке «Конструктор», выход из аккаунта
- **Конструктор** — переключение разделов «Булки», «Соусы», «Начинки»
