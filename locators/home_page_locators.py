import selenium.webdriver as webdriver
from selenium.webdriver.common.by import By


class HomePageLocators:
    HOME_PAGE_TITLE = By.XPATH, "//*[text()='Statistics']"