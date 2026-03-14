import pytest
from selenium import webdriver

from helpers.user import User


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):

    if request.param == "chrome":
        driver = webdriver.Chrome()
    elif request.param == "firefox":
        driver = webdriver.Firefox()

    yield driver
    driver.quit()

@pytest.fixture(params=["chrome", "firefox"])
def driver_user(request):
    
    driver = None
    user = User()
    try:
        user.register_user()
        user.logout()
        
        if request.param == "chrome":
            driver = webdriver.Chrome()
        elif request.param == "firefox":
            driver = webdriver.Firefox()
        yield driver, user
    finally:
        if driver:
            driver.quit()
        user.clear()






