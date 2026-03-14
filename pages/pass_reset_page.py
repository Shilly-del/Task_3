import allure

from locators import PassResetLoc
from pages.base_page import BasePage
from helpers.data_gen import create_password


class PassResetPage(BasePage):

    @allure.step('Ждём загрузку')
    def wait_load(self):
        self.wait_visibility(PassResetLoc.SAVE)

    @allure.step('Заполняем пароль')
    def set_password(self):
        password = create_password()
        self.enter_text(PassResetLoc.PASSWORD_TEXT, password)

    @allure.step('Кликаем "Показать/скрыть пароль')
    def click_show_pass(self):
        self.action_click(PassResetLoc.SHOW_PASSWORD)

    @allure.step('Получаем значение type пароля')
    def check_password_type(self):
        elm = self.find_element(PassResetLoc.PASSWORD_TEXT)
        return elm.get_attribute('type')
