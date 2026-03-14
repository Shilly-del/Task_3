import allure

from constants import Url
from locators import StartLoc
from pages.base_page import BasePage



class StartPage(BasePage):

    @allure.step('Открываем стартовую страницу')
    def open_start(self):
        self.open(Url.BASE)

    @allure.step('Нажимаем "Личный кабинет"')
    def click_sign_in(self):
        self.wait_clickable(StartLoc.SIGN_IN)
        self.action_click(StartLoc.SIGN_IN)

    @allure.step('Ждём загрузку')
    def wait_load(self):
        self.wait_presence(StartLoc.BURGER)
   
    @allure.step('Нажимаем "Конструктор"')
    def click_constructor(self):
        self.wait_clickable(StartLoc.CONSTRUCTOR)
        self.action_click(StartLoc.CONSTRUCTOR)

    @allure.step('Нажимаем "Лента заказов"')
    def click_feed(self):
        self.wait_clickable(StartLoc.FEED)
        self.action_click(StartLoc.FEED)

    @allure.step('Кликаем булочку')
    def click_bun(self):
        self.action_click(StartLoc.BUNS)

    @allure.step('Проверяем появление попапа')
    def check_popup_ingredient_details(self):
        return self.find_element(StartLoc.MODAL)

    @allure.step('Закрываем окно с информацией об ингредиенте')
    def click_modal_close(self):
        self.click(StartLoc.MODAL_CLOSE)

    @allure.step('Проверяем, что окно с деталями закрылось')
    def check_modal_close(self):
        return self.is_element_hidden(StartLoc.MODAL_CLOSE)
        
    @allure.step('Проверяем счётчик булочки')
    def bun_check_counter(self):
        element = self.find_element(StartLoc.BUNS)
        counter = element.find_element(*StartLoc.INGREDIENT_COUNTER).text
        return int(counter)

    @allure.step('Перетаскиваем булочку в конструктор')
    def drug_and_drop_bun(self):
        self.drag_and_drop(StartLoc.BUNS, StartLoc.BURGER)

    @allure.step('Проверяем счётчик ингредиента')
    def ingredient_check_counter(self):
        element = self.find_element(StartLoc.SAUCES_FILLINGS)
        counter = element.find_element(*StartLoc.INGREDIENT_COUNTER).text
        return int(counter)

    @allure.step('Перетаскиваем в конструктор ингредиент')
    def drug_and_drop_ingredient(self):
        self.drag_and_drop(StartLoc.SAUCES_FILLINGS, StartLoc.BURGER)

    @allure.step('Нажимаем "Оформить заказ"')
    def click_place_order(self):
        self.click(StartLoc.PLACE_ORDER)

    @allure.step('Проверяем появление попапа оформления заказа')
    def check_popup_place_order(self):
        return self.find_element(StartLoc.ORDER_POPUP)

    @allure.step('Ждем загрузку модального окна')
    def wait_popup_place_order(self):
        self.find_element(StartLoc.PLACE_ORDER)

    @allure.step('Ждём загрузку')
    def wait_order_popup_loading(self):
        self.wait_element_visible(StartLoc.LOADING)
        self.wait_element_hidden(StartLoc.LOADING)

    @allure.step('Закрываем попап оформления заказа')
    def click_order_place_close(self):
        self.wait_clickable(StartLoc.MODAL_CLOSE)
        self.click(StartLoc.MODAL_CLOSE)

    @allure.step('Получаем номер созданного заказа')
    def get_order_popup_number(self):
        number = self.find_element(StartLoc.ORDER_POPUP_NUMBER)
        return number.text    




    

