from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from src.utils.helpers import wait_for


class LoginPage:
    EMAIL = (By.NAME, "loginId")
    PASSWORD = (By.NAME, "password")

    SUBMIT = (By.XPATH,"//button[@type='submit' and normalize-space()='로그인']")

    def __init__(self, driver):
        self.driver = driver

    def login(self, username, password_value):
        wait_for(
            self.driver,
            lambda d: (
                d.find_element(*self.EMAIL).is_displayed()
                and d.find_element(*self.PASSWORD).is_displayed()
            ),
            timeout=30
        )

        email = self.driver.find_element(*self.EMAIL)
        email.clear()
        email.send_keys(username)

        pwd = self.driver.find_element(*self.PASSWORD)
        pwd.clear()
        pwd.send_keys(password_value)

        submit = wait_for(
            self.driver,
            EC.element_to_be_clickable(self.SUBMIT),
            timeout=30
        )

        self.driver.execute_script("arguments[0].click();", submit)
