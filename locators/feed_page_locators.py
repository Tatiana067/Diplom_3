from selenium.webdriver.common.by import By


class FeedPageLocators:  # Страница Лента заказов Stellar Burgers
    FEED_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")  # заголовок Лента заказов
    TOTAL_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")  # счётчик Выполнено за всё время
    TODAY_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")  # счётчик Выполнено за сегодня
    ORDERS_IN_PROGRESS_LIST = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]/li")  # номера заказов в разделе В работе
