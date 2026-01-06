from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import (
    StaleElementReferenceException,
    ElementClickInterceptedException,
    TimeoutException,
)
from src.pages.base_page import BasePage
from src.utils import locator
import time


class ObjectPage(BasePage):
    def get_detail_field_value(self, label: str) -> str:
        """상세 페이지에서 라벨에 해당하는 값 조회"""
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
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(xpath))
            return True
        except TimeoutException:
            return False

    def wait_item_removed_from_list(self, item_name: str):
        xpath = (By.XPATH, f"//tbody/tr/td[normalize-space()='{item_name}']")
        self.wait_invisible(xpath)

    def wait_for_page_load(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )

    def wait_for_title_change(self, expected_title: str, timeout=10):
        def check_title(driver):
            try:
                return self.get_detail_page_title() == expected_title
            except StaleElementReferenceException:
                return False

        WebDriverWait(self.driver, timeout).until(check_title)

    def is_permission_in_table(self, bucket_name: str, timeout=10) -> bool:
        """권한 테이블에 특정 버킷 존재 확인"""
        try:
            xpath = (By.XPATH, f"//tbody/tr/td[normalize-space()='{bucket_name}']")
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(xpath))
            return True
        except TimeoutException:
            return False

    def wait_and_click_with_retry(self, locator, max_attempts=3, wait_between=2):
        for attempt in range(max_attempts):
            try:
                element = self.wait_clickable(locator)
                element.click()
                return True
            except (StaleElementReferenceException, ElementClickInterceptedException) as e:
                if attempt < max_attempts - 1:
                    time.sleep(wait_between)
                    continue
                else:
                    raise
        return False

    def wait_for_bucket_active(self, timeout=30, poll_interval=3):
        end_time = time.time() + timeout

        while time.time() < end_time:
            time.sleep(poll_interval)
            self.driver.refresh()
            self.wait_for_page_load()

            status = self.get_detail_field_value("상태")
            if status == "활성화":
                return status

        return self.get_detail_field_value("상태")

    def wait_for_user_active(self, timeout=30, poll_interval=3):
        end_time = time.time() + timeout

        while time.time() < end_time:
            time.sleep(poll_interval)
            self.driver.refresh()
            self.wait_for_page_load()

            status = self.get_detail_field_value("상태")
            if status == "활성화":
                return status

        return self.get_detail_field_value("상태")

    def get_permission_status(self, bucket_name: str) -> str:
        """권한 테이블에서 버킷의 상태 조회"""
        xpath = (By.XPATH, f"//tbody/tr[td[normalize-space()='{bucket_name}']]/td[3]")
        element = self.wait_visibility_element(xpath)
        return element.text.strip()

    def wait_for_permission_active(self, bucket_name: str, timeout=30, poll_interval=3):
        """권한 생성/수정 후 활성화 대기 (polling)"""
        end_time = time.time() + timeout

        while time.time() < end_time:
            time.sleep(poll_interval)
            self.driver.refresh()
            self.wait_for_page_load()

            try:
                status = self.get_permission_status(bucket_name)
                if status == "활성화":
                    return status
            except TimeoutException:
                continue

        return self.get_permission_status(bucket_name)

    def refresh_and_wait(self):
        self.driver.refresh()
        self.wait_for_page_load()

    def scroll_to_permission_table(self):
        permission_header = (By.XPATH, "//h6[contains(text(), '사용자 권한')]")
        header = self.wait_visibility_element(permission_header)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'start'});", header)

    def click_with_js(self, locator):
        """헤드리스 환경에서 가려진 요소 클릭"""
        element = self.wait_visibility_element(locator)
        self.driver.execute_script("arguments[0].click();", element)
