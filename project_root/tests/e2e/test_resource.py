import pytest
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage
from src.utils import locator
import time


def test_sc_016_snapshot_crud(logged_in_setup,storage_setup):
    driver = logged_in_setup
    page = BasePage(driver)

    snapshot_name = "team03_e2e"
    updated_snapshot_name = "team03_e2e_edit"

    # 1. 사이드바 > 블록스토리지 > 스냅샷
    page.click(locator.STORAGE_BTN)
    page.click(locator.SNAP_BTN)

    # 2. 스냅샷 생성 버튼
    page.click(locator.SNAP_CREATE_BTN)

    # # 3. 스냅샷 정보 입력
    name_input = page.wait_visibility_element(locator.NAME_INPUT)
    name_input.send_keys(Keys.CONTROL + "a")
    name_input.send_keys(Keys.BACKSPACE)
    name_input.send_keys(snapshot_name)
    
    page.click(locator.SNAP_BLK)
    page.click(locator.SNAP_BLK_OPTION)

    page.click(locator.SUBMIT_BTN)
    page.wait_url_contains("/eci/block-storage/snapshot")
    
    # 4. 생성 확인
    assert "/block-storage/snapshot" in page.current_url(),\
        "⛔ test_sc_016_snapshot_crud - 스냅샷 생성 실패"
    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{snapshot_name}']")
    page.wait_visibility_element(success_xpath)

    # 5. 생성된 스냅샷 클릭
    page.click(success_xpath)

    # 6. 수정
    page.click(locator.EDIT_BTN)

    edit_input = page.wait_visibility_element(locator.NAME_INPUT)
    edit_input.send_keys(Keys.CONTROL + "a")
    edit_input.send_keys(Keys.BACKSPACE)
    edit_input.send_keys(updated_snapshot_name)

    page.click(locator.SAVE_BTN)

    # 7. 수정 확인
    updated_xpath = (By.XPATH, f"//tbody/tr/td[text()='{updated_snapshot_name}']")
    page.wait_visibility_element(updated_xpath)
    assert page.wait_visibility_element(updated_xpath), \
    "⛔ test_sc_016_snapshot_crud - 스냅샷 수정 실패"

    # 8. 삭제 ---- 수정
    # driver.execute_script(
    #     "arguments[0].click();",
    #     driver.find_element(locator.DELETE_BTN)
    # )
    # page.wait_clickable(locator.DELETE_BTN)
    # page.click(locator.DELETE_BTN)
    # page.click(locator.CONFIRM_DELETE_BTN)
    # time.sleep(2)

    # 9. 삭제 확인
    page.wait.until_not(
        lambda d: d.find_elements(By.XPATH, f"//td[text()='{updated_snapshot_name}']")
    )
