import allure

from pages.feed_page import FeedPage
from pages.main_page import MainPage
from url import FEED_URL, MAIN_URL


@allure.suite('Проверка основной функциональности')
class TestMainFunctionality:

    @allure.title('Переход по клику на Конструктор')
    def test_navigate_to_constructor_success(self, driver):
        feed_page = FeedPage(driver)
        feed_page.open_feed_page()
        feed_page.click_constructor_button()

        main_page = MainPage(driver)
        assert main_page.get_current_url() == MAIN_URL
        assert main_page.is_constructor_title_displayed()

    @allure.title('Переход по клику на раздел Лента заказов')
    def test_navigate_to_order_feed_success(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_order_feed_button()

        feed_page = FeedPage(driver)
        assert feed_page.get_current_url() == FEED_URL
        assert feed_page.is_feed_title_displayed()

    @allure.title('При клике на ингредиент появляется всплывающее окно с деталями')
    def test_click_ingredient_opens_details_modal(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_ingredient()

        assert main_page.is_ingredient_modal_displayed()

    @allure.title('Всплывающее окно закрывается кликом по крестику')
    def test_close_ingredient_modal_by_cross_button(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_ingredient()
        main_page.close_modal()

        assert main_page.is_ingredient_modal_closed()

    @allure.title('При добавлении ингредиента в заказ счётчик этого ингредиента увеличивается')
    def test_add_ingredient_increases_counter(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        initial_count = main_page.get_ingredient_counter()
        main_page.add_ingredient_to_order()
        new_count = main_page.get_ingredient_counter()

        assert new_count > initial_count
