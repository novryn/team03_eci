from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By


class BasePage:
    def __init__(self, driver, timeout=30):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def wait_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_visibility_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait_clickable(locator).click()

    def clear_and_type(self, locator, text):
        element = self.wait_visibility_element(locator)
        element.clear()
        if element.get_attribute("value") != "":
            element.send_keys(Keys.CONTROL + "a")
            element.send_keys(Keys.BACKSPACE)
        element.send_keys(text)
        return element

    def get_text(self, locator):
        element = self.wait_visibility_element(locator)
        return element.text.strip()

    def scroll_and_type(self, locator, text):
        element = self.wait_visibility_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        try:
            element.clear()
            element.send_keys(text)
        except Exception:
            actions = ActionChains(self.driver)
            actions.move_to_element(element).click().send_keys(text).perform()

    def js_click(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].click();", element)

    def check_all_boxes(self, locator, min_count=1):
        WebDriverWait(self.driver, 15).until(lambda d: len(d.find_elements(*locator)) >= min_count)
        checkboxes = self.driver.find_elements(*locator)
        for cb in checkboxes:
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", cb)
            self.driver.execute_script("arguments[0].click();", cb)

    def wait_invisibility(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    def wait_for_message(self, locator, timeout=60):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    def current_url(self):
        return self.driver.current_url

    def wait_url_contains(self, text):
        self.wait.until(EC.url_contains(text))

    def wait_invisible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    def get_all_ips(self, row_locator):
        """현재 목록에 보이는 모든 IP 주소를 리스트로 반환합니다."""
        elements = self.find_elements(row_locator)
        return [el.find_element(By.XPATH, "./td[1]").text.strip() for el in elements]

    def get_last_row_ip(self, last_ip_locator):
        """가장 마지막 줄에 추가된 IP 텍스트를 가져옵니다."""
        return self.get_text(last_ip_locator)

    def get_row_count(self, row_locator):
        """현재 테이블의 행 개수를 반환합니다."""
        return len(self.find_elements(row_locator))