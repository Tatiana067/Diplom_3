import allure

from pages.feed_page import FeedPage
from pages.main_page import MainPage


@allure.suite('Раздел «Лента заказов»')
class TestOrderFeed:

    @allure.title('При создании нового заказа счётчик Выполнено за всё время увеличивается')
    def test_create_order_increases_total_counter(self, auth_driver):
        feed_page = FeedPage(auth_driver)
        feed_page.open_feed_page()
        initial_total = feed_page.get_total_orders_count()

        feed_page.click_constructor_button()
        main_page = MainPage(auth_driver)
        main_page.add_ingredient_to_order()
        main_page.click_create_order_button()
        main_page.get_created_order_number()
        main_page.close_modal()

        main_page.click_order_feed_button()
        new_total = feed_page.get_total_orders_count()

        assert new_total > initial_total

    @allure.title('При создании нового заказа счётчик Выполнено за сегодня увеличивается')
    def test_create_order_increases_today_counter(self, auth_driver):
        feed_page = FeedPage(auth_driver)
        feed_page.open_feed_page()
        initial_today = feed_page.get_today_orders_count()

        feed_page.click_constructor_button()
        main_page = MainPage(auth_driver)
        main_page.add_ingredient_to_order()
        main_page.click_create_order_button()
        main_page.get_created_order_number()
        main_page.close_modal()

        main_page.click_order_feed_button()
        new_today = feed_page.get_today_orders_count()

        assert new_today > initial_today

    @allure.title('После оформления заказа его номер появляется в разделе В работе')
    def test_created_order_appears_in_progress_section(self, auth_driver):
        main_page = MainPage(auth_driver)
        main_page.add_ingredient_to_order()
        main_page.click_create_order_button()
        order_number = main_page.get_created_order_number()
        main_page.close_modal()

        main_page.click_order_feed_button()
        feed_page = FeedPage(auth_driver)
        in_progress_number = feed_page.get_order_in_progress_number()

        assert order_number == in_progress_number
