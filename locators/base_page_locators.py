from selenium.webdriver.common.by import By


class BaseLocators:  # Базовая страница Stellar Burgers (шапка сайта)
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']/parent::a")  # кнопка Конструктор
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']/parent::a")  # кнопка Лента Заказов
    LOGO_STELLAR_BURGERS = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]/a")  # логотип Stellar Burgers
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']/parent::a")  # кнопка Личный Кабинет
