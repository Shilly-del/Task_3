from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

from helpers.helper import execute_drag_and_drop

class BasePage():

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url):
        return self.driver.get(url)

    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        self.find_element(locator).click()

    def execute_click(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    def action_click(self, locator):
        element = self.find_element(locator)
        actions = ActionChains(self.driver)
        actions.move_to_element(element).click().perform()

    def drag_and_drop(self, source, target):
        src = self.find_element(source)
        trg = self.find_element(target)
        execute_drag_and_drop(self.driver, src, trg)

    def enter_text(self, locator, text):
        self.find_element(locator).send_keys(text)

    def scroll_to_element(self, element):
        actions = ActionChains(self.driver)
        actions.move_to_element(element).perform()

    def wait_presence(self, locator):
        self.wait.until(EC.presence_of_element_located(locator))

    def wait_visibility(self, locator):
        self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator))

    def get_text(self, locator):
        return self.find_element(locator).text

    def check_url(self):
        return self.driver.current_url

    def wait_new_url(self, url):
        return self.wait.until(EC.url_to_be(url))

    def enter_text_relative(self, locator, text):
        """Метод для ввода текста с RelativeBy локатором"""
        element = self.driver.find_element(locator)
        element.send_keys(text)

    def wait_element_hidden(self, locator):
        self.wait.until(
        lambda d: d.execute_script(
        "return window.getComputedStyle(arguments[0]).visibility;",
        d.find_element(*locator)
        ) == 'hidden'
        )

    def wait_element_visible(self, locator):
        self.wait.until(
        lambda d: d.execute_script(
        "return window.getComputedStyle(arguments[0]).visibility;",
        d.find_element(*locator)
        ) == 'visible'
        )

    def is_element_hidden(self, locator):
        try:
            self.wait.until(
                lambda d: d.execute_script(
                    "return window.getComputedStyle(arguments[0]).visibility;",
                    d.find_element(*locator)
                ) == 'hidden'
            )
            return True
        except:
            return False

