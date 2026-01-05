import pytest
import time
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from src.utils import locator
from src.pages.base_page import BasePage
from src.pages.object_page import ObjectPage


def test_bucket_crud(logged_in_setup):
    driver = logged_in_setup
    page = ObjectPage(driver)
    timestamp = int(time.time())
    bucket_name = f"team3-bucket-{timestamp}"
    bucket_name_renamed = f"{bucket_name}-renamed"

    page.navigate_to_bucket_list()
    page.click(locator.BUCKET_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.BUCKET_NAME_INPUT)
    name_input.clear()
    name_input.send_keys(bucket_name)

    page.click(locator.BUCKET_SUBMIT_BTN)

    page.wait_for_title_change(bucket_name)

    detail_title = page.get_detail_page_title()
    assert detail_title == bucket_name

    page.click(locator.EDIT_BTN)

    name_input = page.wait_visibility_element(locator.BUCKET_NAME_INPUT)
    name_input.clear()
    name_input.send_keys(bucket_name_renamed)

    size_input = page.wait_visibility_element(locator.BUCKET_SIZE_INPUT)
    size_input.clear()
    size_input.send_keys("20")

    page.click(locator.SAVE_BTN)

    page.wait_for_title_change(bucket_name_renamed)

    updated_title = page.get_detail_page_title()
    assert updated_title == bucket_name_renamed

    updated_size = page.get_detail_field_value("크기")
    assert "20" in updated_size

    page.click(locator.DELETE_BTN)
    page.click(locator.MODAL_DELETE_BTN)

    driver.refresh()

    page.wait_for_page_load()

    try:
        page.wait_item_removed_from_list(bucket_name_renamed, timeout=3)
    except TimeoutException:
        pytest.fail(f"버킷 {bucket_name_renamed}이 삭제되지 않았습니다")


def test_user_crud(logged_in_setup):
    driver = logged_in_setup
    page = ObjectPage(driver)
    timestamp = int(time.time())
    user_name = f"team3-user-{timestamp}"
    user_name_renamed = f"{user_name}-renamed"

    page.navigate_to_user_list()

    # 사용자 생성
    page.click(locator.USER_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.USER_NAME_INPUT)
    name_input.clear()
    name_input.send_keys(user_name)
    assert name_input.get_attribute("value") == user_name, (
        f"사용자 이름 입력 실패: expected={user_name}"
    )

    page.click(locator.USER_SUBMIT_BTN)

    assert page.is_item_in_list(user_name), f"사용자 목록에서 {user_name}을 찾을 수 없습니다"

    # 사용자 상세 페이지
    page.click_item_in_list(user_name)

    # 사용자가 잘 생성되었는지 확인
    detail_title = page.get_detail_page_title()
    assert detail_title == user_name, (
        f"사용자 상세 페이지 제목 불일치: expected={user_name}, actual={detail_title}"
    )

    page.click(locator.EDIT_BTN)

    # 이름 변경
    name_input = page.wait_visibility_element(locator.USER_NAME_INPUT)
    name_input.clear()
    name_input.send_keys(user_name_renamed)

    page.click(locator.SAVE_BTN)

    # 변경 확인 - 제목
    updated_title = page.get_detail_page_title()
    assert updated_title == user_name_renamed, (
        f"사용자 이름 변경 실패: expected={user_name_renamed}, actual={updated_title}"
    )

    # 삭제
    page.click(locator.USER_DELETE_BTN)
    page.click(locator.MODAL_DELETE_BTN)

    driver.refresh()
    time.sleep(1)

    try:
        page.wait_item_removed_from_list(user_name_renamed, timeout=3)
    except TimeoutException:
        pytest.fail(f"사용자 {user_name_renamed}이 삭제되지 않았습니다")


def test_permission_crud(logged_in_setup):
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
    name_input.send_keys(bucket_name)
    page.click(locator.BUCKET_SUBMIT_BTN)

    assert page.is_item_in_list(bucket_name), f"버킷 {bucket_name} 생성 실패"

    # Setup: 사용자 생성
    page.navigate_to_user_list()
    page.click(locator.USER_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.USER_NAME_INPUT)
    name_input.clear()
    name_input.send_keys(user_name)
    page.click(locator.USER_SUBMIT_BTN)

    assert page.is_item_in_list(user_name), f"사용자 {user_name} 생성 실패"

    # 사용자 상세 페이지로 이동
    page.click_item_in_list(user_name)

    # Test 1: 권한 생성 (읽기 전용)
    page.click(locator.PERMISSION_ADD_BTN)

    # 오브젝트 스토리지 선택
    page.click(locator.PERMISSION_BUCKET_DROPDOWN)
    bucket_option = locator.get_dropdown_option(bucket_name)
    page.click(bucket_option)

    # 권한 선택
    page.click(locator.PERMISSION_TYPE_DROPDOWN)
    permission_option = locator.get_dropdown_option("읽기 전용")
    page.click(permission_option)

    # 생성
    page.click(locator.PERMISSION_SUBMIT_BTN)

    # Test 2: 권한 확인
    # 테이블에 버킷 이름이 있는지
    assert page.is_item_in_list(bucket_name), f"권한 테이블에 {bucket_name}이 없습니다"

    # 권한 타입 확인
    permission_type_xpath = (By.XPATH, f"//tbody/tr[td[normalize-space()='{bucket_name}']]/td[2]")
    permission_type_element = page.wait_visibility_element(permission_type_xpath)
    assert "읽기 전용" in permission_type_element.text, (
        f"권한 타입 불일치: expected=읽기 전용, actual={permission_type_element.text}"
    )

    # Test 3: 권한 수정 (읽기/쓰기)
    page.click(locator.PERMISSION_EDIT_ICON)

    # 권한 변경
    page.click(locator.PERMISSION_TYPE_DROPDOWN)
    permission_option = locator.get_dropdown_option("읽기/쓰기")
    page.click(permission_option)

    # 저장
    page.click(locator.SAVE_BTN)

    # Test 4: 변경 확인
    permission_type_element = page.wait_visibility_element(permission_type_xpath)
    assert "읽기/쓰기" in permission_type_element.text, (
        f"권한 변경 실패: expected=읽기/쓰기, actual={permission_type_element.text}"
    )

    # Test 5: 권한 삭제
    page.click(locator.PERMISSION_DELETE_ICON)
    page.click(locator.MODAL_DELETE_BTN)

    # Test 6: 삭제 확인 - "권한이 없습니다" 메시지 표시
    driver.refresh()
    time.sleep(1)

    no_permission_msg = page.wait_visibility_element(locator.USER_NO_PERMISSION_MSG)
    assert no_permission_msg.is_displayed(), (
        "권한 삭제 후 '권한이 없습니다' 메시지가 표시되지 않습니다"
    )

    # Teardown: 사용자 삭제
    page.click(locator.USER_DELETE_BTN)
    page.click(locator.MODAL_DELETE_BTN)

    driver.refresh()
    time.sleep(1)

    try:
        page.wait_item_removed_from_list(user_name, timeout=3)
    except TimeoutException:
        pytest.fail(f"사용자 {user_name} 삭제 실패")

    # Teardown: 버킷 삭제
    page.navigate_to_bucket_list()
    page.click_item_in_list(bucket_name)

    page.click(locator.DELETE_BTN)
    page.click(locator.MODAL_DELETE_BTN)

    driver.refresh()
    time.sleep(1)

    try:
        page.wait_item_removed_from_list(bucket_name, timeout=3)
    except TimeoutException:
        pytest.fail(f"버킷 {bucket_name} 삭제 실패")
