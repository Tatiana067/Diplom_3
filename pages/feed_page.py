import allure

from locators.feed_page_locators import FeedPageLocators
from pages.base_page import BasePage
from url import FEED_URL


class FeedPage(BasePage):
    @allure.step('Открыть страницу Лента заказов')
    def open_feed_page(self):
        self._driver.get(FEED_URL)

    @allure.step('Проверить отображение заголовка Лента заказов')
    def is_feed_title_displayed(self):
        return self._wait_visible(FeedPageLocators.FEED_TITLE).is_displayed()

    @allure.step('Получить счётчик Выполнено за всё время')
    def get_total_orders_count(self):
        return int(self._get_text(FeedPageLocators.TOTAL_ORDERS_COUNTER))

    @allure.step('Получить счётчик Выполнено за сегодня')
    def get_today_orders_count(self):
        return int(self._get_text(FeedPageLocators.TODAY_ORDERS_COUNTER))

    @allure.step('Получить номер заказа в разделе В работе')
    def get_order_in_progress_number(self):
        return self._get_text(FeedPageLocators.ORDERS_IN_PROGRESS_LIST).lstrip('0')
