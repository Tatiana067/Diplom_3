from selenium.webdriver.common.by import By


class MainPageLocators:  # Главная страница Stellar Burgers (Конструктор)
    CONSTRUCTOR_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")  # заголовок Конструктора
    INGREDIENT_BUN = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient')][1]")  # первый ингредиент (булочка)
    INGREDIENT_COUNTER = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient')][1]//p[contains(@class, 'counter_counter__num')]")  # счётчик первого ингредиента
    BASKET_DROP_AREA = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor_basket__list')]")  # область конструктора для перетаскивания ингредиентов
    INGREDIENT_DETAILS_MODAL = (By.XPATH, "//h2[text()='Детали ингредиента']")  # заголовок модального окна с деталями ингредиента
    CLOSE_MODAL_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//button[contains(@class, 'Modal_modal__close')]")  # кнопка закрытия модального окна (крестик)
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")  # кнопка Войти в аккаунт
    CREATE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")  # кнопка Оформить заказ
    ORDER_MODAL_NUMBER = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//h2[contains(@class, 'Modal_modal__title_shadow')]")  # номер заказа в модальном окне после оформления
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")  # тёмный фон (оверлей) модального окна
    LOADER_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal__loading')]")  # перекрывающий оверлей загрузки
