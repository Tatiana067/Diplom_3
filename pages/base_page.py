import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators.main_page_locators import MainPageLocators
from locators.base_page_locators import BaseLocators
from url import BASE_URL

TIMEOUT = 10


class BasePage:
    def __init__(self, driver):
        self._driver = driver

    @allure.step('Открыть страницу по URL')
    def _open_url(self, url):
        self._driver.get(url)

    @allure.step('Ожидание видимости элемента')
    def _wait_visible(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self._driver, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step('Ожидание кликабельности элемента')
    def _wait_clickable(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self._driver, timeout).until(EC.element_to_be_clickable(locator))

    @allure.step('Ожидание скрытия элемента')
    def _wait_invisible(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self._driver, timeout).until(EC.invisibility_of_element_located(locator))

    @allure.step('Ожидание выполнения условия')
    def _wait_until(self, condition, timeout=TIMEOUT):
        return WebDriverWait(self._driver, timeout).until(condition)

    @allure.step('Клик по элементу')
    def _click(self, locator, timeout=TIMEOUT):
        self._wait_invisible(MainPageLocators.LOADER_OVERLAY, timeout)
        self._wait_clickable(locator, timeout).click()

    @allure.step('Клик по элементу через JavaScript')
    def _js_click(self, locator, timeout=TIMEOUT):
        element = self._wait_visible(locator, timeout)
        self._driver.execute_script("arguments[0].click();", element)

    @allure.step('Ввод текста в поле')
    def _send_keys(self, locator, text, timeout=TIMEOUT):
        self._wait_visible(locator, timeout).send_keys(text)

    @allure.step('Получение текста элемента')
    def _get_text(self, locator, timeout=TIMEOUT):
        return self._wait_visible(locator, timeout).text

    @allure.step('Перетаскивание элемента (Drag and Drop)')
    def _drag_and_drop(self, source_locator, target_locator, timeout=TIMEOUT):
        source = self._wait_visible(source_locator, timeout)
        target = self._wait_visible(target_locator, timeout)
        self._driver.execute_script("""
            const dataTransfer = new DataTransfer();
            arguments[0].dispatchEvent(new DragEvent('dragstart', { dataTransfer, bubbles: true }));
            arguments[1].dispatchEvent(new DragEvent('drop', { dataTransfer, bubbles: true }));
            arguments[0].dispatchEvent(new DragEvent('dragend', { dataTransfer, bubbles: true }));
        """, source, target)

    @allure.step('Открыть главную страницу')
    def open_main_page(self):
        self._open_url(BASE_URL)

    @allure.step('Кликнуть на кнопку Конструктор')
    def click_constructor_button(self):
        self._click(BaseLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Кликнуть на кнопку Лента Заказов')
    def click_order_feed_button(self):
        self._click(BaseLocators.ORDER_FEED_BUTTON)

    @allure.step('Получить текущий URL')
    def get_current_url(self):
        return self._driver.current_url
