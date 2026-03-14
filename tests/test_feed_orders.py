import allure

from pages import StartPage, SignInPage, ProfilePage, UserHistoryPage, OrderFeedPage

class TestFeedOrders:

    @allure.title('Проверка клика по заказу')
    def test_click_order(self, driver_user):
        '''
        Авторизуемся под созданным пользователем, создаём заказ,
        кликаем по заказу, проверяем появление окна с деталями.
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
        sign_in.wait_load()

        start.drug_and_drop_bun()
        start.drug_and_drop_ingredient()
        start.click_place_order()
        start.wait_order_popup_loading()
        start.click_order_place_close()
        start.click_sign_in()

        profile = ProfilePage(driver)
        profile.wait_load()
        profile.click_history()

        user_history = UserHistoryPage(driver)
        user_history.wait_load()
        user_history.click_order()

        assert user_history.check_popup_place_order()

    @allure.title('Проверка, что заказ из истории заказов пользователя отображается в ленте')
    def test_click_order_history_feed(self, driver_user):
        '''
        Авторизуемся под созданным пользователем, создаём заказ,
        проверяем, что он есть в истории и в ленте.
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
        start.drug_and_drop_bun()
        start.drug_and_drop_ingredient()
        start.click_place_order()
        start.wait_order_popup_loading()
        order_popup_number = start.get_order_popup_number()
        start.click_order_place_close()
        start.click_sign_in()

        profile = ProfilePage(driver)
        profile.wait_load()
        profile.click_history()

        user_history = UserHistoryPage(driver)
        user_history.wait_load()
        last_order = user_history.get_last_order()
        user_history_number = user_history.get_order_number(last_order)
        start.click_feed()

        order_feed = OrderFeedPage(driver)
        order_feed.wait_load()
                
        assert f'#0{order_popup_number}' == user_history_number
        assert order_feed.check_order_in_feed(user_history_number)

    @allure.title('Проверка счётчиков заказов в ленте заказов')
    def test_feed_counters(self, driver_user):
        '''
        Проверяем, что при создании заказа счётчики "Выполнено за всё время"
        и "Выполнено за сегодня" увеличиваются.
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
        start.click_feed()

        order_feed = OrderFeedPage(driver)
        order_feed.wait_load()
        counter_all_before = order_feed.get_counter_all()
        counter_today_before = order_feed.get_counter_today()

        start.click_constructor()
        start.wait_load()
        start.drug_and_drop_bun()
        start.drug_and_drop_ingredient()
        start.click_place_order()
        start.wait_order_popup_loading()
        start.click_order_place_close()
        start.click_feed()
        order_feed.wait_load()

        counter_all_after = order_feed.get_counter_all()
        counter_today_after = order_feed.get_counter_today()

        assert counter_all_after > counter_all_before
        assert counter_today_after > counter_today_before
