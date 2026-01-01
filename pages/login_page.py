from selenium.webdriver.common.by import By

class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    # Locators
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "loginBtn")
    SUCCESS_MSG = (By.ID, "success")
    ERROR_MSG = (By.ID, "error")

    def open(self, url):
        self.driver.get(url)

    def login(self, username, password):
        self.driver.find_element(*self.USERNAME).send_keys(username)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.LOGIN_BTN).click()

    def is_login_successful(self):
        return self.driver.find_element(*self.SUCCESS_MSG).is_displayed()
    def is_login_failed(self):
        return self.driver.find_element(*self.ERROR_MSG).is_displayed()
