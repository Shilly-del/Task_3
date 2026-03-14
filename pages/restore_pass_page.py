import allure

from locators import RestorePassLoc, UniLoc
from pages.base_page import BasePage
from helpers.data_gen import create_email
from selenium.webdriver.support.relative_locator import locate_with


class RestorePassPage(BasePage):
 
    @allure.step('Ждём загрузку')
    def wait_load(self):
        self.wait_visibility(RestorePassLoc.RESTORE)
    
    @allure.step('Нажимаем на поле "Email"')
    def click_email(self):
        self.click(RestorePassLoc.EMAIL)

    @allure.step('Вводим Email')
    def set_email(self):
        self.click_email()
        email = create_email()
        label = self.find_element(RestorePassLoc.EMAIL)
        field = locate_with(*UniLoc.FIELD).near(label)
        self.enter_text_relative(field, email)

    @allure.step('Нажимаем на кнопку "Восстановить"')
    def click_restore(self):
        self.click(RestorePassLoc.RESTORE)
