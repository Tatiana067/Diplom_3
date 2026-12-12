# Diplom_3
# Дипломный проект. Задание 3: Тестирование веб-приложения

UI-автотесты для проверки веб-приложения **Stellar Burgers** в браузерах **Google Chrome** и **Mozilla Firefox** с формированием отчётов **Allure**.

## Структура проекта
* `locators/` — локаторы элементов страниц (`BaseLocators`, `MainPageLocators`, `FeedPageLocators`, `LoginPageLocators`).
* `pages/` — классы страниц по Page Object (`BasePage`, `MainPage`, `FeedPage`, `LoginPage`).
* `tests/` — директория с тестами:
  * `test_main_functionality.py` — тесты основной функциональности (`TestMainFunctionality`).
  * `test_order_feed.py` — тесты раздела «Лента заказов» (`TestOrderFeed`).
* `conftest.py` — фикстуры для запуска тестов в Chrome и Firefox и авторизации пользователя.
* `data.py` — данные тестового пользователя (`UserData`).
* `url.py` — базовый URL и адреса страниц сервиса.
* `pytest.ini` — конфигурационный файл `pytest`.
* `requirements.txt` — список зависимостей проекта (`pytest`, `selenium`, `allure-pytest`).

## Запуск тестов

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

2. Запустите тесты с сохранением результатов для Allure:
```bash
pytest --alluredir=allure-results
```

3. Сформируйте и откройте отчёт Allure в браузере:
```bash
allure serve allure-results
```

## Что проверяют тесты

### 1. Основная функциональность (`test_main_functionality.py`)
1. **`test_navigate_to_constructor_success`** — переход по клику на Конструктор.
2. **`test_navigate_to_order_feed_success`** — переход по клику на раздел Лента заказов.
3. **`test_click_ingredient_opens_details_modal`** — открытие всплывающего окна с деталями при клике на ингредиент.
4. **`test_close_ingredient_modal_by_cross_button`** — закрытие всплывающего окна кликом по крестику.
5. **`test_add_ingredient_increases_counter`** — увеличение счётчика ингредиента при добавлении его в заказ.

### 2. Раздел Лента заказов (`test_order_feed.py`)
6. **`test_create_order_increases_total_counter`** — увеличение счётчика «Выполнено за всё время» после создания нового заказа.
7. **`test_create_order_increases_today_counter`** — увеличение счётчика «Выполнено за сегодня» после создания нового заказа.
8. **`test_created_order_appears_in_progress_section`** — появление номера оформленного заказа в разделе В работе.
