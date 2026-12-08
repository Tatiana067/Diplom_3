import pytest
from selenium import webdriver

from data import UserData
from pages.login_page import LoginPage


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    if request.param == 'chrome':
        browser = webdriver.Chrome()
    elif request.param == 'firefox':
        browser = webdriver.Firefox()

    browser.maximize_window()
    yield browser
    browser.quit()


@pytest.fixture
def auth_driver(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(UserData.EMAIL, UserData.PASSWORD)
    return driver
