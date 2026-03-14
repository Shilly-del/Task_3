import allure

from locators import ProfilePageLoc
from pages.base_page import BasePage


class ProfilePage(BasePage):

    @allure.step('Кликаем "История заказов"')
    def click_history(self):
        self.click(ProfilePageLoc.HISTORY)

    @allure.step('Ждём загрузку')
    def wait_load(self):
        self.wait_presence(ProfilePageLoc.EXIT)

    @allure.step('Кликаем "Выход"')
    def click_exit(self):
        self.click(ProfilePageLoc.EXIT)
