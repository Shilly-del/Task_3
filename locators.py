from selenium.webdriver.common.by import By


class UniLoc:
    FIELD = By.XPATH, '//*[contains(@class, "text input__textfield")]'
    BUNS = By.XPATH, '//a[contains(@class, "BurgerIngredient_ingredient") and ./p[contains(text(), "булка")]]'

class StartLoc:
    SIGN_IN = By.XPATH, '//*[contains(@class, "AppHeader_header__linkText") and text() = "Личный Кабинет"]'
    PLACE_ORDER = By.XPATH, '//button[text() = "Оформить заказ"]'
    CONSTRUCTOR = By.XPATH, '//*[contains(@class, "AppHeader_header__linkText") and text() = "Конструктор"]'
    BURGER = By.XPATH, '//*[contains(@class, "BurgerConstructor_basket")]'
    FEED = By.XPATH, '//*[contains(@class, "AppHeader_header__linkText") and text() = "Лента Заказов"]'
    BUNS = By.XPATH, '//a[contains(@class, "BurgerIngredient_ingredient") and ./p[contains(text(), "булка")]]'
    MODAL = By.XPATH, '//section[contains(@class, "Modal_modal_opened") and .//*[contains(text(), "Детали ингредиента")]]'
    MODAL_CLOSE = By.XPATH, '//button[contains(@class, "Modal_modal__close")]'
    INGREDIENT_COUNTER = By.XPATH, './/*[contains(@class, "counter_counter")]'
    SAUCES_FILLINGS = By.XPATH, '//a[contains(@class, "BurgerIngredient_ingredient") and ./p[not(contains(text(), "булка"))]]'
    ORDER_POPUP = By.XPATH, '//div[contains(@class, "Modal_modal_opened")]'
    OVERLAY_SECTION = By.XPATH, '//section[contains(@class, "Modal_modal_overlay")]'
    LOADING = By.XPATH, '//img[@alt="loading animation"]'
    ORDER_POPUP_NUMBER = By.XPATH, '//h2[contains(@class, "Modal_modal__title_shadow")]'
    ORDER_NUMBER = By.CSS_SELECTOR, 'p.text.text_type_digits-default'


class SignInLoc:
    
    RESTORE_PASS = By.XPATH, '//*[contains(@class, "Auth_link") and text() = "Восстановить пароль"]'

    EMAIL = By.XPATH, '//*[contains(@class, "input__placeholder") and text() = "Email"]'
    
    PASSWORD = By.XPATH, '//*[contains(@class, "input__placeholder") and text() = "Пароль"]'
    ENTER = By.XPATH, '//button[text() = "Войти"]'

class RestorePassLoc:

    EMAIL = By.XPATH, '//*[contains(@class, "input__placeholder") and text() = "Email"]'
    RESTORE = By.XPATH, '//*[contains(@class, "button_button_type_primary") and text() = "Восстановить"]'


class PassResetLoc:
    SAVE = By.XPATH, '//*[contains(@class, "button_button_type_primary") and text() = "Сохранить"]'
    SHOW_PASSWORD = By.XPATH, '//div[@class="input__icon input__icon-action"]'
    PASSWORD_TEXT = By.CSS_SELECTOR, '[name = "Введите новый пароль"]'


class ProfilePageLoc:
    HISTORY = (By.XPATH, '//a[text() = "История заказов"]')
    EXIT = (By.XPATH, '//button[text() = "Выход"]')

class UserHistoryLoc:
    ORDER = (By.XPATH, '//li[contains(@class, "OrderHistory_listItem")]')
    ORDER_POPUP = (By.XPATH, '//*[contains(@class, "Modal_orderBox")]')
    ORDERS = (By.CSS_SELECTOR, 'ul[class*="OrderHistory_profileList"]')
    ORDER_NUMBER = (By.CSS_SELECTOR, 'p.text.text_type_digits-default')

class OrderFeedLoc:
    ORDERS = By.XPATH, '//*[contains(@class, "OrderHistory_listItem")]'
    COUNTER_ALL = By.XPATH, '//p[contains(text(), "Выполнено за все время:")]/following-sibling::p[contains(@class, "OrderFeed_number")]'
    COUNTER_TODAY = By.XPATH, '//p[contains(text(), "Выполнено за сегодня:")]/following-sibling::p[contains(@class, "OrderFeed_number")]'
    