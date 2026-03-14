import allure

from pages.base_page import BasePage
from locators import UserHistoryLoc


class UserHistoryPage(BasePage):

    @allure.step('Кликаем по заказу')
    def click_order(self):
        self.wait_clickable(UserHistoryLoc.ORDER)
        self.click(UserHistoryLoc.ORDER)

    @allure.step('Проверяем появление попапа при клике по заказу')
    def check_popup_place_order(self):
        return self.find_element(UserHistoryLoc.ORDER_POPUP)

    @allure.step('Прокручиваем к последнему элементу')
    def get_last_order(self):
        order_list = self.find_elements(UserHistoryLoc.ORDER)
        last_order = order_list[-1]
        return last_order

    @allure.step('Получаем номер заказа')
    def get_order_number(self, element):
        number = element.find_element(*UserHistoryLoc.ORDER_NUMBER)
        return number.text

    @allure.step('Ждём загрузку списка заказов')
    def wait_load(self):
        self.wait_presence(UserHistoryLoc.ORDERS)
