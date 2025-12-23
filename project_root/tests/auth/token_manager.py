import os
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from dotenv import load_dotenv, set_key
from src.pages.login_page import LoginPage

ENV_PATH = ".env"


def is_token_valid(token: str) -> bool:
    if not token:
        return False

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Host": "portal.gov.elice.cloud",
    }

    try:
        resp = requests.get(
            "https://portal.gov.elice.cloud/api/user/resource/network/network_interface",
            headers=headers,
            timeout=5,
        )
        return resp.status_code == 200
    except requests.RequestException:
        return False


class TokenManager:
    def __init__(self):
        load_dotenv(ENV_PATH)

        raw = os.getenv("ECI_ACCESS_TOKEN")

        if raw and is_token_valid(raw):
            self.token = raw
            return

        self.username = os.getenv("ECI_USERNAME")
        self.password = os.getenv("ECI_PASSWORD")

        if not self.username or not self.password:
            raise RuntimeError("ECI_USERNAME / ECI_PASSWORD 환경 변수가 없습니다.")

        self.token = self._login_and_get_token()
        set_key(ENV_PATH, "ECI_ACCESS_TOKEN", self.token)

    def _create_driver(self):
        options = Options()
        options.add_argument("--start-maximized")
        return webdriver.Chrome(options=options)

    def _login_and_get_token(self):
        driver = self._create_driver()
        try:
            driver.get("https://qatrack.elice.io/eci/home")
            login_page = LoginPage(driver)
            login_page.login(self.username, self.password)

            from selenium.webdriver.support.ui import WebDriverWait
            WebDriverWait(driver, 30).until(
                lambda d: d.execute_script(
                    "return window.localStorage.getItem('accessToken') !== null;"
                )
            )

            token = driver.execute_script(
                "return window.localStorage.getItem('accessToken');"
            )

            if not token:
                raise RuntimeError("accessToken 추출 실패")

            return token
        finally:
            driver.quit()

    def get_token(self):
        return self.token