import allure

from locators import OrderFeedLoc
from pages.base_page import BasePage
from helpers.helper import create_order_locator


class OrderFeedPage(BasePage):

    @allure.step('Ждём загрузку')
    def wait_load(self):
        self.wait_presence(OrderFeedLoc.COUNTER_ALL)

    @allure.step('Проверяем наличие заказа в ленте заказов')
    def check_order_in_feed(self, number):
        locator = create_order_locator(number)
        number = self.find_element(locator)
        return number.text

    @allure.step('Получаем значение счётчика "Выполнено за всё время')
    def get_counter_all(self):
        counter = self.find_element(OrderFeedLoc.COUNTER_ALL).text
        return int(counter)

    @allure.step('Получаем значение счётчика "Выполнено за сегодня')
    def get_counter_today(self):
        counter = self.find_element(OrderFeedLoc.COUNTER_TODAY).text
        return int(counter)

    


   

    

