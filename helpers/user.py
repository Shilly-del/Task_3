import requests
import allure

from constants import Api
from helpers.data_gen import generate_random_string


class User:

    @allure.step('Создание пользователя')
    def __init__(self):
        self.email = f'{generate_random_string(7)}@gmail.com'
        self.password = generate_random_string(10)
        self.name = generate_random_string(7)

        self.payload = {
            "email": self.email,
            "password": self.password,
            "name": self.name
        }

    @allure.step('Регистрация пользователя')
    def register_user(self):
        r = requests.post(Api.REGISTER_USER, data=self.payload)
        self.token = r.json()['accessToken']
        self.headers = {'authorization': self.token}

    @allure.step('Удаление пользователя')
    def clear(self):
        headers = {'authorization': self.token}
        requests.delete(Api.AUTH_USER, headers=headers)

    @allure.step('Логаут')
    def logout(self):
        headers = {'authorization': self.token}
        requests.post(Api.LOGOUT, headers=headers)
