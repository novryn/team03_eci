import pytest
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage
from src.utils import locator
import time

def test_sc_015_blk_storage_edit_delete(logged_in_setup, storage_setup):
    driver = logged_in_setup
    page = BasePage(driver)

    original_name = "disk-team03-e2etest"
    updated_name = "team03_e2e_edit"

    # 1. 사이드바 > 블록스토리지 클릭
    page.click(locator.STORAGE_BTN)
    page.click(locator.BLK_STORAGE_BTN)

    # 2. 생성된 블록스토리지 클릭
    blk_xpath = (By.XPATH, f"//tbody/tr/td[text()='{original_name}']")
    page.click(blk_xpath)

    # 3. 수정 버튼 클릭
    page.click(locator.EDIT_BTN)

    # 4. 수정
    name_input = page.wait_visibility_element(locator.NAME_INPUT)
    name_input.send_keys(Keys.CONTROL + "a")
    name_input.send_keys(Keys.BACKSPACE)
    name_input.send_keys(updated_name)

    page.click(locator.SAVE_BTN)

    # 5. 수정 확인
    title_elem = page.wait_visibility_element((By.XPATH, f"//h5[normalize-space()='{updated_name}']"))
    assert title_elem.text == updated_name, \
        f"⛔ test_sc_015_blk_storage_edit_delete - 블록스토리지 수정 실패 (기대: {updated_name})"

    # 6. 삭제
    page.click(locator.DELETE_BTN)
    page.wait_visibility_element((By.XPATH, "//div[@role='dialog']"))
    page.click(locator.DELETE_CONFIRM_BTN)
    time.sleep(1)
    page.wait.until_not(
        lambda d: d.find_elements(By.XPATH, f"//tbody/tr/td[text()='{updated_name}']")
    )
    assert "/block-storage/block-storage" in page.current_url(),\
        "⛔ test_sc_015_blk_storage_edit_delete - 스냅샷 삭제 실패"


@pytest.mark.e2e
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
    title = page.wait_visibility_element((By.XPATH, f"//h5[normalize-space()='{updated_snapshot_name}']"))
    assert title.text == updated_snapshot_name, \
        f"⛔ test_sc_016_snapshot_crud - 스냅샷 수정 실패 (기대: {updated_snapshot_name})"

    # 8. 스냅샷 삭제
    page.click(locator.DELETE_BTN)
    page.wait_visibility_element((By.XPATH, "//div[@role='dialog']"))
    page.click(locator.DELETE_CONFIRM_BTN)

    # 9. 삭제 확인
    page.wait.until_not(
        lambda d: d.find_elements(By.XPATH, f"//td[text()='{updated_snapshot_name}']")
    )
    assert "/block-storage/snapshot" in page.current_url(),\
        "⛔ test_sc_016_snapshot_crud - 스냅샷 삭제 실패"
    
    # 10. 블록스토리지 삭제 - 추가
    page.click(locator.STORAGE_BTN)
    page.click(locator.BLK_STORAGE_BTN)
    blk_xpath = (By.XPATH, f"//tbody/tr/td[text()='disk-team03-e2etest']")
    page.click(blk_xpath)
    page.click(locator.DELETE_BTN)
    page.wait_visibility_element((By.XPATH, "//div[@role='dialog']"))
    page.click(locator.DELETE_CONFIRM_BTN)

    

@pytest.mark.e2e
def test_sc_017_scheduler_crud(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)

    scheduler_name = "team03_e2e"
    updated_scheduler_name = "team03_e2e_edit"
    updated_cron_expr = "1 2 * * *"
    updated_max_snapshot = "10"

    # 1. 사이드바 > 블록스토리지 > 스냅샷 스케줄러
    page.click(locator.STORAGE_BTN)
    page.click(locator.SCHEDULER_BTN)

    # 2. 스냅샷 스케줄러 생성 버튼
    page.click(locator.SCHEDULER_CREATE_BTN)

    # 3. 스냅샷 스케줄러 생성
    name_input = page.wait_visibility_element(locator.NAME_INPUT)
    name_input.send_keys(Keys.CONTROL + "a")
    name_input.send_keys(Keys.BACKSPACE)
    name_input.send_keys(scheduler_name)

    # 대상 블록스토리지 선택
    page.click(locator.SNAP_BLK)
    page.click(locator.SNAP_BLK_OPTION)

    page.click(locator.SUBMIT_BTN)
    page.wait_url_contains("/block-storage/snapshot-scheduler")

    # 5. 생성 확인
    assert "/block-storage/snapshot-scheduler" in page.current_url(), \
        "⛔ test_sc_017_scheduler_crud - 스냅샷 스케줄러 생성 실패"

    scheduler_row = (By.XPATH, f"//tbody/tr/td[text()='{scheduler_name}']")
    page.wait_visibility_element(scheduler_row)

    # 6. 생성된 스케줄러 클릭
    page.click(scheduler_row)

    # 7. 수정
    page.click(locator.EDIT_BTN)

    edit_name_input = page.wait_visibility_element(locator.NAME_INPUT)
    edit_name_input.send_keys(Keys.CONTROL + "a")
    edit_name_input.send_keys(Keys.BACKSPACE)
    edit_name_input.send_keys(updated_scheduler_name)

    cron_edit_input = page.wait_visibility_element(locator.CRON_INPUT)
    cron_edit_input.send_keys(Keys.CONTROL + "a")
    cron_edit_input.send_keys(Keys.BACKSPACE)
    cron_edit_input.send_keys(updated_cron_expr)

    max_edit_input = page.wait_visibility_element(locator.MAX_INPUT)
    max_edit_input.send_keys(Keys.CONTROL + "a")
    max_edit_input.send_keys(Keys.BACKSPACE)
    max_edit_input.send_keys(updated_max_snapshot)

    page.click(locator.SAVE_BTN)

    # 9. 수정 확인 (상세 페이지 기준)
    title = page.wait_visibility_element(
        (By.XPATH, f"//h5[normalize-space()='{updated_scheduler_name}']")
    )
    assert title.is_displayed(), "⛔ test_sc_017_scheduler_crud - 스케줄러 상세 타이틀 미표시"
    assert title.text == updated_scheduler_name, \
        "⛔ test_sc_017_scheduler_crud - 스냅샷 스케줄러 이름 수정 실패"
    
    cron_input = page.wait_visibility_element(locator.EDIT_CRON)
    assert cron_input.text.strip() == updated_cron_expr, \
        f"⛔ test_sc_017_scheduler_crud - cron 수정 실패 (기대: {updated_cron_expr}, 실제: {cron_input.text})"

    max_input = page.wait_visibility_element(locator.EDIT_MAX)
    assert max_input.text.strip() == updated_max_snapshot, \
        "⛔ test_sc_017_scheduler_crud - 최대 스냅샷 수 수정 실패"

    # 10. 삭제
    page.click(locator.DELETE_BTN)
    page.wait_visibility_element((By.XPATH, "//div[@role='dialog']"))
    page.click(locator.DELETE_CONFIRM_BTN)

    # 삭제 확인
    page.wait.until_not(
        lambda d: d.find_elements(By.XPATH, f"//td[text()='{updated_scheduler_name}']")
    )

    assert "/block-storage/snapshot-scheduler" in page.current_url(), \
        "⛔ test_sc_017_scheduler_crud - 스냅샷 스케줄러 삭제 실패"
    
    # 10. 블록스토리지 삭제 - 추가
    page.click(locator.STORAGE_BTN)
    page.click(locator.BLK_STORAGE_BTN)
    blk_xpath = (By.XPATH, f"//tbody/tr/td[text()='disk-team03-e2etest']")
    page.click(blk_xpath)
    page.click(locator.DELETE_BTN)
    page.wait_visibility_element((By.XPATH, "//div[@role='dialog']"))
    page.click(locator.DELETE_CONFIRM_BTN)
    