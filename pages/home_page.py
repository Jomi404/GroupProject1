from pages.base_page import BasePage
from locators.home_page_locators import HomePageLocators


class HomePage(BasePage):
    locators = HomePageLocators()

    def page_is_opened(self) -> bool:
        return self.element_is_visible(self.locators.HOME_PAGE_TITLE).is_displayed()