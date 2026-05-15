import os
import time
from dotenv import load_dotenv

from data.user_factory import UserFactory
from pages.home_page import HomePage

load_dotenv()
class TestLoginPage:
    def test_correct_login(self, driver, login_as):
        user = UserFactory.custom_user(os.getenv("LOGIN"), os.getenv("PASSWORD"), role="user")
        login_as(user)
        page = HomePage(driver)
        time.sleep(2)
        
        assert page.page_is_opened(), "Home page is not opened after login with correct credentials"
        
        
