from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import (
    StaleElementReferenceException,
    ElementClickInterceptedException,
)
from src.pages.base_page import BasePage
from src.utils import locator
import time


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
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(xpath))
            return True
        except:
            return False

    def wait_item_removed_from_list(self, item_name: str):
        xpath = (By.XPATH, f"//tbody/tr/td[normalize-space()='{item_name}']")
        self.wait_invisible(xpath)  # timeout=20 고정

    def wait_for_page_load(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )

    def wait_for_title_change(self, expected_title: str, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda d: self.get_detail_page_title() == expected_title
        )

    def is_permission_in_table(self, bucket_name: str, timeout=10) -> bool:
        """사용자 권한 테이블에 특정 버킷이 있는지 확인"""
        try:
            from selenium.webdriver.support.ui import WebDriverWait

            # 간단하게 모든 td를 찾아서 텍스트 비교
            def check_bucket_in_table(driver):
                tds = driver.find_elements(By.XPATH, "//tbody/tr/td")
                return any(bucket_name in td.text for td in tds)

            WebDriverWait(self.driver, timeout).until(check_bucket_in_table)
            return True
        except:
            return False

    def wait_for_permission_status_stable(self, bucket_name: str, timeout=30):
        def is_stable(driver):
            try:
                # 1. 테이블에 권한이 있는지 확인
                if not self.is_permission_in_table(bucket_name):
                    return False

                # 2. 상태가 "활성화"인지 확인
                status_xpath = (By.XPATH, f"//tbody/tr[td[text()='{bucket_name}']]/td[3]")
                status = driver.find_element(*status_xpath).text

                # "활성화" 상태면 안정
                return status == "활성화"
            except:
                return False

        WebDriverWait(self.driver, timeout).until(is_stable)

        # 추가 안전 대기
        time.sleep(1)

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
