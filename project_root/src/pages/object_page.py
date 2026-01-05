from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from src.pages.base_page import BasePage
from src.utils import locator


class ObjectPage(BasePage):
    def get_detail_field_value(self, label: str) -> str:
        """
        상세 페이지에서 라벨에 해당하는 값을 가져옴
        """
        xpath = (
            f"//p[normalize-space()='{label}']"
            "/following-sibling::div[1]"
            "//*[self::p or self::span][1]"
        )
        element = self.wait.until(EC.visibility_of_element_located((By.XPATH, xpath)))
        return element.text.strip()

    def get_detail_page_title(self) -> str:
        return self.get_text(locator.DETAIL_PAGE_TITLE)

    def navigate_to_bucket_list(self):
        self.click(locator.OBJECT_STORAGE_MENU)
        self.click(locator.BUCKET_MENU)

    def navigate_to_user_list(self):
        self.click(locator.OBJECT_STORAGE_MENU)
        self.click(locator.USER_MENU)

    def click_item_in_list(self, item_name: str):
        xpath = (By.XPATH, f"//tbody/tr/td[normalize-space()='{item_name}']")
        self.click(xpath)

    def is_item_in_list(self, item_name: str, timeout=10) -> bool:
        try:
            xpath = (By.XPATH, f"//tbody/tr/td[normalize-space()='{item_name}']")
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC

            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(xpath))
            return True
        except:
            return False

    def wait_item_removed_from_list(self, item_name: str, timeout=3):
        xpath = (By.XPATH, f"//tbody/tr/td[normalize-space()='{item_name}']")
        self.wait_invisibility_element(xpath, timeout)

    def wait_for_page_load(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )

    def wait_for_title_change(self, expected_title: str, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda d: self.get_detail_page_title() == expected_title
        )
