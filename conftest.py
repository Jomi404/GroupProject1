import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from config import BASE_URL
from pages.login_page import LoginPage


@pytest.fixture(scope="function")
def driver():
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--guest")
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

@pytest.fixture
def login_as(driver):
    def _login_as(user):
        print(f"DEBUG: BASE_URL is {BASE_URL}")
        page = LoginPage(driver)
        page.open(BASE_URL)
        page.fill_in_login_form(user)
        return page
    return _login_as