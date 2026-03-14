import allure

from constants import Url
from pages import StartPage, SignInPage, RestorePassPage, PassResetPage


class TestRestorePass:

    @allure.title('Проверка перехода на страницу восстановления пароля по кнопке «Восстановить пароль')
    def test_click_restore_pass(self, driver):
        '''
        Открываем стартовую страницу, нажимаем "Восстановить пароль",
        проверяем переход на страницу восстановления пароля
        '''
        start = StartPage(driver)
        start.open_start()
        start.wait_load()
        start.click_sign_in()

        sign_in = SignInPage(driver)
        sign_in.wait_load()
        sign_in.click_restore_pass()

        assert sign_in.check_url() == Url.FORGOT_PASS

    @allure.title('Проверка клика по кнопке "Восстановить" на странице восстановления пароля')
    def test_click_restore(self, driver):
        '''
        Проверяем переход на страницу сброса пароля после ввода почты 
        и клика по кнопке "Восстановить" 
        '''

        start = StartPage(driver)
        start.open_start()
        start.wait_load()
        start.click_sign_in()

        sign_in = SignInPage(driver)
        sign_in.wait_load()
        sign_in.click_restore_pass()

        restore_pass = RestorePassPage(driver)
        restore_pass.wait_load()
        restore_pass.set_email()
        restore_pass.click_restore()

        pass_reset = PassResetPage(driver)
        pass_reset.wait_load()

        assert pass_reset.check_url() == Url.RESET_PASS

    @allure.title('Проверка клика по кнопке "показать/скрыть пароль"')
    def test_click_show_pass(self, driver):
        '''
        Проверяем клик по кнопке "Показать/скрыть пароль" на странице сброса пароля
        '''

        start = StartPage(driver)
        start.open_start()
        start.wait_load()
        start.click_sign_in()

        sign_in = SignInPage(driver)
        sign_in.wait_load()
        sign_in.click_restore_pass()

        restore_pass = RestorePassPage(driver)
        restore_pass.wait_load()
        restore_pass.set_email()
        restore_pass.click_restore()

        pass_reset = PassResetPage(driver)
        pass_reset.wait_load()
        pass_reset.set_password()
        pass_reset.click_show_pass()

        assert pass_reset.check_password_type() == 'text'
