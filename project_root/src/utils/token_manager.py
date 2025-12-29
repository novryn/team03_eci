import os
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options
from dotenv import load_dotenv
from src.pages.login_page import LoginPage
from src.utils.exceptions import UiCredentialNotProvidedError, UiTokenExtractionError


class UiTokenManager:
    def __init__(self):
        load_dotenv()
        self.username = os.getenv("ECI_USERNAME")
        self.password = os.getenv("ECI_PASSWORD")

        if not self.username or not self.password:
            raise UiCredentialNotProvidedError("ECI_USERNAME / ECI_PASSWORD 없음")


    def _create_driver(self):
        options = Options()
        options.add_argument("--start-maximized")
        return webdriver.Chrome(options=options)


    def login_and_get_token(self):
        driver = self._create_driver()
        try:
            driver.get("https://qatrack.elice.io/eci/home")
            LoginPage(driver).login(self.username, self.password)

            
            WebDriverWait(driver, 30).until(
                lambda d: d.execute_script(
                    "return window.localStorage.getItem('accessToken') !== null;"
                )
            )

            token = driver.execute_script(
                "return window.localStorage.getItem('accessToken');"
            )

            if not token:
                raise UiTokenExtractionError("accessToken 추출 실패")

            return token
        finally:
            driver.quit()


