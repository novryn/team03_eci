from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys


class BasePage:
    def __init__(self, driver, timeout=20):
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
        assert element.get_attribute("value") == text, f"입력 실패: {text}가 입력되지 않았습니다."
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

    # 가상클러스터
    def wait_invisible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))
