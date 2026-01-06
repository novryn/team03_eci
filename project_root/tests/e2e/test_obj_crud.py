import pytest
import time
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.utils import locator
from src.pages.object_page import ObjectPage


def test_sc_020_bucket_crud(logged_in_setup):
    driver = logged_in_setup
    page = ObjectPage(driver)
    timestamp = int(time.time())
    bucket_name = f"team3-bucket-{timestamp}"
    bucket_name_renamed = f"{bucket_name}-renamed"

    page.navigate_to_bucket_list()
    page.click(locator.BUCKET_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.BUCKET_NAME_INPUT)
    name_input.clear()
    name_input.clear_and_type(bucket_name)
    assert name_input.get_attribute("value") == bucket_name, (
        "⛔test_sc_020_bucket_crud - 버킷 이름 입력 실패: "
        f"expected={bucket_name}, actual={name_input.get_attribute('value')}"
    )

    page.click(locator.BUCKET_SUBMIT_BTN)
    page.wait_for_title_change(bucket_name)

    detail_title = page.get_detail_page_title()
    assert detail_title == bucket_name, (
        f"⛔test_sc_020_bucket_crud - 버킷 생성 실패: expected={bucket_name}, actual={detail_title}"
    )

    page.click(locator.EDIT_BTN)

    name_input = page.wait_visibility_element(locator.BUCKET_NAME_INPUT)
    name_input.clear()
    name_input.clear_and_type(bucket_name_renamed)

    size_input = page.wait_visibility_element(locator.BUCKET_SIZE_INPUT)
    size_input.clear()
    size_input.clear_and_type("20")

    page.click(locator.SAVE_BTN)
    page.wait_for_title_change(bucket_name_renamed)

    updated_title = page.get_detail_page_title()
    assert updated_title == bucket_name_renamed, (
        "⛔test_sc_020_bucket_crud - 버킷 이름 변경 실패: "
        f"expected={bucket_name_renamed}, actual={updated_title}"
    )

    updated_size = page.get_detail_field_value("크기")
    assert "20" in updated_size, (
        f"⛔test_sc_020_bucket_crud - 버킷 크기 변경 실패: expected=20, actual={updated_size}"
    )

    page.click(locator.DELETE_BTN)
    page.click(locator.MODAL_DELETE_BTN)

    driver.refresh()
    page.wait_for_page_load()

    try:
        page.wait_item_removed_from_list(bucket_name_renamed)
    except TimeoutException:
        pytest.fail(f"버킷 삭제 실패: {bucket_name_renamed}이 목록에 여전히 존재합니다")


def test_sc_021_user_crud(logged_in_setup):
    driver = logged_in_setup
    page = ObjectPage(driver)
    timestamp = int(time.time())
    user_name = f"team3-user-{timestamp}"
    user_name_renamed = f"{user_name}-renamed"

    page.navigate_to_user_list()
    page.click(locator.USER_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.USER_NAME_INPUT)
    name_input.clear()
    name_input.clear_and_type(user_name)
    assert name_input.get_attribute("value") == user_name, (
        "⛔test_sc_021_user_crud - 사용자 이름 입력 실패: "
        f"expected={user_name}, actual={name_input.get_attribute('value')}"
    )

    page.click(locator.USER_SUBMIT_BTN)

    assert page.is_item_in_list(user_name), (
        f"⛔test_sc_021_user_crud - 사용자 생성 실패: {user_name}이 목록에 없습니다"
    )

    page.click_item_in_list(user_name)

    detail_title = page.get_detail_page_title()
    assert detail_title == user_name, (
        "⛔test_sc_021_user_crud - 사용자 상세 페이지 제목 불일치: "
        f"expected={user_name}, actual={detail_title}"
    )

    page.click(locator.EDIT_BTN)

    name_input = page.wait_visibility_element(locator.USER_NAME_INPUT)
    name_input.clear()
    name_input.clear_and_type(user_name_renamed)

    page.click(locator.SAVE_BTN)
    page.wait_for_title_change(user_name_renamed)

    updated_title = page.get_detail_page_title()
    assert updated_title == user_name_renamed, (
        "⛔test_sc_021_user_crud - 사용자 이름 변경 실패: "
        f"expected={user_name_renamed}, actual={updated_title}"
    )

    page.click(locator.USER_DELETE_BTN)
    page.click(locator.MODAL_DELETE_BTN)

    driver.refresh()
    page.wait_for_page_load()

    try:
        page.wait_item_removed_from_list(user_name_renamed)
    except TimeoutException:
        pytest.fail(f"사용자 삭제 실패: {user_name_renamed}이 목록에 여전히 존재합니다")


def test_sc_022_permission_crud(logged_in_setup):
    driver = logged_in_setup
    page = ObjectPage(driver)
    timestamp = int(time.time())
    bucket_name = f"team3-bucket-{timestamp}"
    user_name = f"team3-user-{timestamp}"

    # Setup: 버킷 생성
    page.navigate_to_bucket_list()
    page.click(locator.BUCKET_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.BUCKET_NAME_INPUT)
    name_input.clear()
    name_input.clear_and_type(bucket_name)

    page.click(locator.BUCKET_SUBMIT_BTN)
    page.wait_for_title_change(bucket_name)

    detail_title = page.get_detail_page_title()
    assert detail_title == bucket_name, (
        "⛔test_sc_022_permission_crud - Setup 실패: "
        f"버킷 생성 실패 - expected={bucket_name}, actual={detail_title}"
    )

    # 버킷 활성화 대기
    status = page.wait_for_bucket_active()
    assert status == "활성화", (
        f"⛔test_sc_022_permission_crud - Setup 실패: 버킷 미활성화 - {status}"
    )

    # Setup: 사용자 생성
    page.navigate_to_user_list()
    page.click(locator.USER_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.USER_NAME_INPUT)
    name_input.clear()
    name_input.clear_and_type(user_name)

    page.click(locator.USER_SUBMIT_BTN)

    assert page.is_item_in_list(user_name), (
        f"⛔test_sc_022_permission_crud - Setup 실패: 사용자 {user_name} 생성 실패"
    )

    page.click_item_in_list(user_name)

    # 사용자 활성화 대기
    status = page.wait_for_user_active()
    assert status == "활성화", (
        f"⛔test_sc_022_permission_crud - Setup 실패: 사용자 미활성화 - {status}"
    )

    page.refresh_and_wait()

    # Test 1: 권한 생성
    page.click(locator.PERMISSION_ADD_BTN)

    page.click(locator.PERMISSION_BUCKET_DROPDOWN)
    bucket_option = locator.get_dropdown_option(bucket_name)
    page.click(bucket_option)

    page.click(locator.PERMISSION_TYPE_DROPDOWN)
    permission_option = locator.get_dropdown_option("읽기 전용")
    page.click(permission_option)

    page.click(locator.PERMISSION_SUBMIT_BTN)

    # 권한 활성화 대기
    status = page.wait_for_permission_active(bucket_name)
    assert status == "활성화", (
        f"⛔test_sc_022_permission_crud - 권한 생성 실패: {bucket_name} 상태={status}"
    )

    page.refresh_and_wait()

    # Test 2: 권한 확인
    page.scroll_to_permission_table()

    assert page.is_permission_in_table(bucket_name), (
        f"⛔test_sc_022_permission_crud - 권한 생성 실패: {bucket_name} 권한이 테이블에 없습니다"
    )

    permission_type_xpath = (By.XPATH, f"//tbody/tr[td[normalize-space()='{bucket_name}']]/td[2]")
    permission_type_element = page.wait_visibility_element(permission_type_xpath)
    assert "읽기 전용" in permission_type_element.text, (
        "⛔test_sc_022_permission_crud - 권한 타입 불일치: "
        f"expected=읽기 전용, actual={permission_type_element.text}"
    )

    # Test 3: 권한 수정
    page.wait_visibility_element(locator.PERMISSION_EDIT_ICON)
    page.wait_and_click_with_retry(locator.PERMISSION_EDIT_ICON)

    page.click(locator.PERMISSION_TYPE_DROPDOWN)
    permission_option = locator.get_dropdown_option("읽기/쓰기")
    page.click(permission_option)

    modal_save_btn = (
        By.XPATH,
        "//div[@role='dialog']//button[@type='submit' and normalize-space()='저장']",
    )
    page.click(modal_save_btn)

    # 권한 수정 후 활성화 대기
    status = page.wait_for_permission_active(bucket_name)
    assert status == "활성화", (
        f"⛔test_sc_022_permission_crud - 권한 수정 실패: {bucket_name} 상태={status}"
    )

    page.refresh_and_wait()

    # Test 4: 변경 확인
    permission_type_element = page.wait_visibility_element(permission_type_xpath)
    assert "읽기/쓰기" in permission_type_element.text, (
        "⛔test_sc_022_permission_crud - 권한 변경 실패: "
        f"expected=읽기/쓰기, actual={permission_type_element.text}"
    )

    # Test 5: 권한 삭제
    page.wait_and_click_with_retry(locator.PERMISSION_DELETE_ICON)
    page.click(locator.MODAL_DELETE_BTN)

    # 삭제 처리 대기 + 새로고침
    time.sleep(3)  # 삭제 API 처리 대기
    page.refresh_and_wait()

    # 권한 완전 삭제 확인
    try:
        page.wait_item_removed_from_list(bucket_name)
    except TimeoutException:
        pytest.fail(f"권한 삭제 실패: {bucket_name}이 테이블에 여전히 존재합니다")

    page.refresh_and_wait()

    # Test 6: 권한 테이블 삭제 확인
    no_permission_msg = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located(locator.USER_NO_PERMISSION_MSG)
    )
    assert no_permission_msg.is_displayed(), (
        "⛔test_sc_022_permission_crud - 권한 삭제 실패: "
        "'권한이 없습니다' 메시지가 표시되지 않습니다"
    )

    # Teardown: 사용자 삭제
    page.click(locator.USER_DELETE_BTN)
    page.click(locator.MODAL_DELETE_BTN)

    page.refresh_and_wait()

    try:
        page.wait_item_removed_from_list(user_name)
    except TimeoutException:
        pytest.fail(f"Teardown 실패: 사용자 {user_name} 삭제 실패")

    # Teardown: 버킷 삭제
    page.navigate_to_bucket_list()
    page.click_item_in_list(bucket_name)

    page.click(locator.DELETE_BTN)
    page.click(locator.MODAL_DELETE_BTN)

    page.refresh_and_wait()

    try:
        page.wait_item_removed_from_list(bucket_name)
    except TimeoutException:
        pytest.fail(f"Teardown 실패: 버킷 {bucket_name} 삭제 실패")
