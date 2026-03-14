import allure

from locators import SignInLoc, UniLoc
from pages.base_page import BasePage
from selenium.webdriver.support.relative_locator import locate_with


class SignInPage(BasePage):

    @allure.step('Ждём загрузку')
    def wait_load(self):
        self.wait_visibility(SignInLoc.RESTORE_PASS)

    @allure.step('Нажимаем "Восстановить пароль"')
    def click_restore_pass(self):
        self.click(SignInLoc.RESTORE_PASS)

    @allure.step('Нажимаем на поле "Email"')
    def click_email(self):
        self.click(SignInLoc.EMAIL)

    @allure.step('Вводим Email')
    def set_email(self, email):
        self.click_email()
        label = self.find_element(SignInLoc.EMAIL)
        field = locate_with(*UniLoc.FIELD).near(label)
        self.enter_text_relative(field, email)

    @allure.step('Нажимаем на поле "Пароль"')
    def click_password(self):
        self.click(SignInLoc.PASSWORD)

    @allure.step('Вводим пароль')
    def set_password(self, password):
        self.click_password()
        label = self.find_element(SignInLoc.PASSWORD)
        field = locate_with(*UniLoc.FIELD).near(label)
        self.enter_text_relative(field, password)

    @allure.step('Заполняем форму авторизации')
    def set_user_info(self, email, password):
        self.set_email(email)
        self.set_password(password)

    @allure.step('Кликаем "Войти')
    def click_enter(self):
        self.click(SignInLoc.ENTER)
