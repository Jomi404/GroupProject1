from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):
    locators = LoginPageLocators()

    def fill_in_login_form(self, user):
        self.element_is_visible(self.locators.USERNAME_INPUT).send_keys(user.username)
        
        self.element_is_visible(self.locators.PASSWORD_INPUT).send_keys(user.password)

        self.element_is_clickable(self.locators.SUBMIT_BUTTON).click()
