import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage, TIMEOUT


class MainPage(BasePage):
    @allure.step('Проверить отображение заголовка Соберите бургер')
    def is_constructor_title_displayed(self):
        return self._wait_visible(MainPageLocators.CONSTRUCTOR_TITLE).is_displayed()

    @allure.step('Кликнуть на ингредиент')
    def click_ingredient(self):
        self._click(MainPageLocators.INGREDIENT_BUN)

    @allure.step('Проверить открытие окна с деталями ингредиента')
    def is_ingredient_modal_displayed(self):
        return self._wait_visible(MainPageLocators.INGREDIENT_DETAILS_MODAL).is_displayed()

    @allure.step('Закрыть всплывающее окно крестиком')
    def close_modal(self):
        close_btn = self._wait_visible(MainPageLocators.CLOSE_MODAL_BUTTON)
        self._driver.execute_script("arguments[0].click();", close_btn)
        WebDriverWait(self._driver, TIMEOUT).until(
            EC.invisibility_of_element_located(MainPageLocators.MODAL_OVERLAY)
        )

    @allure.step('Проверить, что окно с деталями ингредиента закрылось')
    def is_ingredient_modal_closed(self):
        return WebDriverWait(self._driver, TIMEOUT).until(
            EC.invisibility_of_element_located(MainPageLocators.INGREDIENT_DETAILS_MODAL)
        )

    @allure.step('Перетащить ингредиент в конструктор')
    def add_ingredient_to_order(self):
        self._drag_and_drop(MainPageLocators.INGREDIENT_BUN, MainPageLocators.BASKET_DROP_AREA)

    @allure.step('Получить значение счётчика ингредиента')
    def get_ingredient_counter(self):
        return int(self._get_text(MainPageLocators.INGREDIENT_COUNTER))

    @allure.step('Нажать кнопку Оформить заказ')
    def click_create_order_button(self):
        self._click(MainPageLocators.CREATE_ORDER_BUTTON)

    @allure.step('Получить номер оформленного заказа из окна')
    def get_created_order_number(self):
        WebDriverWait(self._driver, TIMEOUT).until(
            lambda driver: self._get_text(MainPageLocators.ORDER_MODAL_NUMBER) != '9999'
        )
        return self._get_text(MainPageLocators.ORDER_MODAL_NUMBER)

    @allure.step('Закрыть всплывающее окно крестиком')
    def close_modal(self):
        close_button = self._wait_visible(MainPageLocators.CLOSE_MODAL_BUTTON)
        self._driver.execute_script("arguments[0].click();", close_button)
        WebDriverWait(self._driver, TIMEOUT).until(
            EC.invisibility_of_element_located(MainPageLocators.MODAL_OVERLAY)
        )

