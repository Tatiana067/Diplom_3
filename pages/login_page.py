import allure

from locators.login_page_locators import LoginPageLocators
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from url import LOGIN_URL


class LoginPage(BasePage):
    @allure.step('Открыть страницу входа')
    def open_login_page(self):
        self._driver.get(LOGIN_URL)

    @allure.step('Авторизоваться в системе')
    def login(self, email, password):
        self._send_keys(LoginPageLocators.EMAIL_INPUT, email)
        self._send_keys(LoginPageLocators.PASSWORD_INPUT, password)
        self._click(LoginPageLocators.LOGIN_BUTTON)
        self._wait_visible(MainPageLocators.CREATE_ORDER_BUTTON)
