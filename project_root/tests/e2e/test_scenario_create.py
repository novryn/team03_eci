import pytest
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from src.utils import locator
from src.pages.base_page import BasePage


@pytest.mark.e2e
def test_sc_003_storage_create(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)
    target_storage_name = "disk-team03-e2etest"

    page.click(locator.STORAGE_BTN)
    page.click(locator.BLK_STORAGE_BTN)
    page.click(locator.BLK_CREATE_BTN)

    page.clear_and_type(locator.NAME_INPUT, target_storage_name)

    page.click(locator.DISK_DROPDOWN)
    page.click(locator.IMAGE_OPTION)
    page.click(locator.SUBMIT_BTN)

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_storage_name}']")
    success_element = page.wait_visibility_element(success_xpath)
    assert success_element is not None, "스토리지가 목록에 나타나지 않았습니다."
    assert success_element.is_displayed()


@pytest.mark.e2e
def test_sc_004_vnet_create(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)
    target_vnet_name = "vnet-team03-e2etest"
    availability_zone = "gov-central-01-a"

    page.click(locator.NETWORK_BTN)
    page.click(locator.VNET_BTN)
    page.click(locator.VNET_CREATE_BTN)

    page.clear_and_type(locator.NAME_INPUT, target_vnet_name)
    page.click(locator.VC_AZ_DROPDOWN)
    page.click((By.XPATH, locator.VC_AZ_OPTION_XPATH.format(availability_zone)))
    page.click(locator.SUBMIT_BTN)

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_vnet_name}']")
    success_element = page.wait_visibility_element(success_xpath)
    assert success_element.is_displayed(), "VNet 생성 후 목록에서 확인할 수 없습니다."


@pytest.mark.e2e
def test_sc_005_subnet_create(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)
    target_vnet_name = "vnet-team03-e2etest"
    target_subnet_name = "subnet-team03-e2etest"
    
    page.click(locator.NETWORK_BTN)
    page.click(locator.SUBNET_BTN)
    page.click(locator.SUBNET_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.NAME_INPUT)
    name_input.clear()
    if name_input.get_attribute("value") != "":
        name_input.send_keys(Keys.CONTROL + "a")
        name_input.send_keys(Keys.BACKSPACE)
    name_input.send_keys(target_subnet_name)
    assert name_input.get_attribute("value") == target_subnet_name, f"입력된 이름이 {target_subnet_name}과 일치하지 않습니다."

    page.click(locator.VNET_DROPDOWN)
    vnet_option_xpath = (By.XPATH, f"//li[@role='option' and contains(., '{target_vnet_name}')]")
    vnet_option = page.wait_visibility_element(vnet_option_xpath)
    assert vnet_option is not None, f"선택하려는 VNet 옵션({target_vnet_name})이 화면에 나타나지 않았습니다."
    page.click(vnet_option_xpath)
    
    submit_btn = page.wait_visibility_element(locator.SUBMIT_BTN)
    assert submit_btn.is_enabled(), "서브넷 생성 버튼이 활성화되지 않았습니다."
    page.click(locator.SUBMIT_BTN)

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_subnet_name}']")
    success_element = page.wait_visibility_element(success_xpath)
    assert success_element is not None, "서브넷이 생성되었으나 목록에서 찾을 수 없습니다."
    assert success_element.is_displayed(), "서브넷 항목이 목록 화면에 정상적으로 표시되지 않습니다."


@pytest.mark.e2e
def test_sc_006_vm_create(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)
    target_vm_name = "vm-team03-e2etest"
    username = "team03"
    password = "admin1212!@"
    confirm_password = "admin1212!@"
    target_subnet_name = "subnet-team03-e2etest"
    target_storage_name = "disk-team03-e2etest"

    page.click(locator.COMPUTE_BTN)
    page.click(locator.VM_BTN)
    page.click(locator.VM_CREATE_BTN)

    page.clear_and_type(locator.NAME_INPUT, target_vm_name)
    
    element = driver.find_element(*locator.INSTANCE_BTN)
    driver.execute_script("arguments[0].click();", element)

    page.wait_visibility_element(locator.USERNAME_INPUT).send_keys(username)
    page.scroll_and_type(locator.PASSWORD_INPUT, password)
    page.scroll_and_type(locator.CONFIRM_PASSWORD_INPUT, confirm_password)

    page.click(locator.NETWORKING_TAB)
    page.click(locator.SUBNET_INPUT)
    page.click((By.XPATH, f"//li[@role='option' and contains(., '{target_subnet_name}')]"))

    page.click(locator.STORAGE_TAB)
    page.click(locator.BLK_STORAGE_INPUT)
    page.click((By.XPATH, f"//li[@role='option' and contains(., '{target_storage_name}')]"))

    page.click(locator.REVIEW_CREATE_TAB)
    page.click(locator.VM_FINAL_CREATE_BTN)

    info = page.wait_visibility_element(locator.VM_INFO_TITLE)
    assert info.is_displayed(), "VM 생성 완료 후 정보 타이틀이 보이지 않습니다."

    page.click(locator.VM_BTN)
    success_element = page.wait_visibility_element((By.XPATH, f"//tbody/tr/td[text()='{target_vm_name}']"))
    assert success_element.is_displayed(), "VM이 목록에 최종 반영되지 않았습니다."


@pytest.mark.e2e
def test_sc_007_vm_edit(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)
    target_vm_edit_name = "vm-team03-e2etest-edit"

    page.click(locator.COMPUTE_BTN)
    page.click(locator.VM_BTN)

    page.wait_visibility_element(locator.VM_NAME).click()
    page.click(locator.VM_EDIT_BTN)

    page.clear_and_type(locator.NAME_INPUT, target_vm_edit_name)

    save_btn = page.wait_visibility_element(locator.VM_SAVE_BTN)
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", save_btn)
    page.click(save_btn)

    edited_element = page.wait_visibility_element((By.XPATH, f"//*[text()='{target_vm_edit_name}']"))
    assert edited_element.is_displayed(), "수정된 이름이 화면에 표시되지 않습니다."


@pytest.mark.e2e
def test_sc_008_vm_delete(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)

    page.click(locator.COMPUTE_BTN)
    page.click(locator.VM_BTN)
    page.wait_visibility_element(locator.VM_EDIT_NAME).click()
    page.click(locator.VM_DELETE_BTN)

    page.check_all_boxes(locator.CHECK_BOXES_ALL, min_count=5)
    page.js_click(locator.VM_FINAL_DELETE_BTN)

    done_msg = page.wait_for_message(locator.VM_DELETE_DONE_MSG)
    assert done_msg is not None, "삭제 완료 메시지가 나타나지 않았습니다."
    
    is_closed = page.wait_invisibility(locator.DELETE_DIALOG)
    assert is_closed, "삭제 완료 후에도 다이얼로그가 닫히지 않았습니다."

    list_view = page.wait_visibility_element(locator.VM_BTN)
    assert list_view.is_displayed(), "목록 화면으로 복귀하지 못했습니다."