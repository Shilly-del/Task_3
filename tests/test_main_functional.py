import allure

from constants import Url
from pages import StartPage, SignInPage, OrderFeedPage

class TestMainFuctional:

    @allure.title('Проверка клика по кнопке "Конструктор"')
    def test_click_constructor(self, driver):
        '''
        Открываем страницу, уходим со стартовой страницы на ленту заказов,
        кликаем кнопку "Конструктор" 
        '''
        start = StartPage(driver)
        start.open_start()
        start.wait_load()
        start.click_feed()

        order_feed = OrderFeedPage(driver)
        order_feed.wait_load()
        start.click_constructor()
        start.wait_load()

        assert start.check_url() == f'{Url.BASE}/'

    @allure.title('Проверка клика по кнопке "Лента заказов"')
    def test_click_order_feed(self, driver):
        '''
        Проверяем переход на страницу ленты заказов при клике
        по ссылке "Лента заказов"
        '''
        start = StartPage(driver)
        start.open_start()
        start.click_feed()
        start.wait_new_url(Url.FEED)

        assert start.check_url() == Url.FEED

    @allure.title('Проверка появления окна с деталями при клике по ингредиенту')
    def test_click_ingredient(self, driver):
        '''
        Кликаем по ингредиенту, проверяем появление окна с деталями.
        '''
        start = StartPage(driver)
        start.open_start()
        start.wait_load()
        start.click_bun()

        assert start.check_popup_ingredient_details()

    @allure.title('Проверка, что окно с деталями ингредиента закрывается при клике по крестику')
    def test_ingredient_close_modal(self, driver):
        '''
        Открываем окно с деталями ингредиента, проверяем, что
        оно закрывается при клике по крестику
        '''
        start = StartPage(driver)
        start.open_start()
        start.wait_load()
        start.click_bun()
        start.click_modal_close()

        assert start.check_modal_close()

    @allure.title('Проверка, что при при добавлении булочки в заказ увеличивается '
                  'каунтер данного ингредиента')
    def test_bun_counter(self, driver):
        '''
        Переносим ингредиент в заказ, проверяем, что его каунтер увеличился.
        '''
        start = StartPage(driver)
        start.open_start()
        start.wait_load()
        start.drug_and_drop_bun()

        assert start.bun_check_counter() == 2

    @allure.title('Проверка, что при при добавлении ингредиента в заказ, увеличивается '
                  'каунтер данного ингредиента')
    def test_ingredient_counter(self, driver):
        '''
        Переносим ингредиент заказ, проверяем, что его каунтер увеличился.
        '''
        start = StartPage(driver)
        start.open_start()
        start.wait_load()
        counter = start.ingredient_check_counter()
        start.drug_and_drop_ingredient()

        assert start.ingredient_check_counter() == counter + 1

    @allure.title('Проверка заказа залогиненным пользователем')
    def test_sign_in(self, driver_user):
        '''
        Используем фикстуру, которая регистрирует пользователя, авторизуемся,
        собираем заказ, проверяем что сообщение об успешном создании появилось.
        '''
        driver, user = driver_user
        start = StartPage(driver)
        start.open_start()
        start.wait_load()
        start.click_sign_in()

        sign_in = SignInPage(driver)
        sign_in.wait_load()
        sign_in.set_user_info(user.email, user.password)
        sign_in.click_enter()

        start.wait_load()
        start.drug_and_drop_bun()
        start.drug_and_drop_ingredient()
        start.click_place_order()

        assert start.check_popup_place_order()
