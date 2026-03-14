import allure

from constants import Url
from pages import StartPage, SignInPage, ProfilePage, UserHistoryPage


class TestProfile:

    @allure.title('Проверка клика по кнопке "Личный кабинет"')
    def test_click_sign_in(self, driver):
        '''
        Проверяем переход на страницу регистрации/входа в личный кабинет
        при нажатии кнопки "Личный кабинет"
        '''

        start = StartPage(driver)
        start.open_start()
        start.wait_load()
        start.click_sign_in()

        sign_in = SignInPage(driver)
        sign_in.wait_load()

        assert sign_in.check_url() == Url.LOGIN

    @allure.title('Проверка перехода в раздел "История заказов"')
    def test_sign_in(self, driver_user):
        '''
        Используем фикстуру, которая регистрирует пользователя и удаляет его после теста,
        далее проверяем флоу: авторизация пользователя, клик по ссылке "Лента заказов"
        на странице профиля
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
        start.click_sign_in()

        profile = ProfilePage(driver)
        profile.wait_load()
        profile.click_history()
        
        user_history = UserHistoryPage(driver)
        user_history.wait_load()

        assert user_history.check_url() == Url.USER_HISTORY

    @allure.title('Проверка выхода из аккаунта')
    def test_logout(self, driver_user):
        '''
        Проверяем клик по ссылке "Выход" на странице профиля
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
        start.click_sign_in()

        profile = ProfilePage(driver)
        profile.wait_load()
        profile.click_exit()
        sign_in.wait_new_url(Url.LOGIN)

        assert start.check_url() == Url.LOGIN
