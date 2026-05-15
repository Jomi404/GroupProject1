import selenium.webdriver as webdriver
from selenium.webdriver.common.by import By


class LoginPageLocators:
    USERNAME_INPUT = By.CSS_SELECTOR, "#email"
    PASSWORD_INPUT = By.CSS_SELECTOR, "#password"
    SUBMIT_BUTTON = By.CSS_SELECTOR, "*[type='submit']"
    ERROR_NOTIFICATION = By.XPATH, "//div[text()='Invalid email or password']"
