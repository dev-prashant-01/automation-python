import os
from utils.driver import get_web_driver
from pages.login_page import LoginPage

def test_login_success():
    driver = get_web_driver()
    login_page = LoginPage(driver)

    file_path = os.path.abspath("test-site/login.html")
    login_page.open(f"file:///{file_path}")

    login_page.login("admin", "admin123")

    assert login_page.is_login_successful()

    driver.quit()
    
def test_login_failure():
    driver = get_web_driver()
    login_page = LoginPage(driver)

    file_path = os.path.abspath("test-site/login.html")
    login_page.open(f"file:///{file_path}")

    login_page.login("dharni", "admin123")

    assert login_page.is_login_failed()

    driver.quit()
