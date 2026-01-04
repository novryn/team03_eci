import pytest
import time
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.utils import locator
from src.pages.base_page import BasePage
from selenium.webdriver.common.action_chains import ActionChains


def test_storage_create(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)
    target_storage_name = "disk-team03-e2etest"

    page.click(locator.STORAGE_BTN)
    page.click(locator.BLK_STORAGE_BTN)
    page.click(locator.BLK_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.NAME_INPUT)
    name_input.clear()

    if name_input.get_attribute("value") != "":
        name_input.send_keys(Keys.CONTROL + "a")
        name_input.send_keys(Keys.BACKSPACE)
    
    name_input.send_keys(target_storage_name)
    assert name_input.get_attribute("value") == target_storage_name

    page.click(locator.DISK_DROPDOWN)
    page.click(locator.IMAGE_OPTION)
    page.click(locator.SUBMIT_BTN)

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_storage_name}']")
    success_element = page.wait_visibility_element(success_xpath)
    assert success_element.is_displayed()


def test_vnet_create(logged_in_setup):
    driver = logged_in_setup
    wait = WebDriverWait(driver, 10)
    target_vnet_name = "vnet-team03-e2etest"
    page = BasePage(driver)

    page.click(locator.NETWORK_BTN)
    page.click(locator.VNET_BTN)
    page.click(locator.VNET_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.NAME_INPUT)
    name_input.clear()

    if name_input.get_attribute("value") != "":
        name_input.send_keys(Keys.CONTROL + "a")
        name_input.send_keys(Keys.BACKSPACE)

    name_input.send_keys(target_vnet_name)
    assert name_input.get_attribute("value") == target_vnet_name

    page.click(locator.SUBMIT_BTN)

    success_element = wait.until(EC.visibility_of_element_located(
        (By.XPATH, f"//tbody/tr/td[text()='{target_vnet_name}']")
    ))
    assert success_element.is_displayed()


def test_subnet_create(logged_in_setup):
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
    assert name_input.get_attribute("value") == target_subnet_name

    page.click(locator.VNET_DROPDOWN)
    vnet_option_xpath = (By.XPATH, f"//li[@role='option' and contains(., '{target_vnet_name}')]")
    page.click(vnet_option_xpath)
    page.click(locator.SUBMIT_BTN)

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_subnet_name}']")
    success_element = page.wait_visibility_element(success_xpath)
    assert success_element.is_displayed()


def test_nic_create(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)
    target_subnet_name = "subnet-team03-e2etest"
    target_nic_name = "vm-team03-e2etest-nic"

    page.click(locator.NETWORK_BTN)
    page.click(locator.NIC_BTN)
    page.click(locator.NIC_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.NAME_INPUT)
    name_input.clear()

    if name_input.get_attribute("value") != "":
        name_input.send_keys(Keys.CONTROL + "a")
        name_input.send_keys(Keys.BACKSPACE)

    name_input.send_keys(target_nic_name)
    assert name_input.get_attribute("value") == target_nic_name

    page.click(locator.SUBNET_DROPDOWN)
    subnet_option_xpath = (By.XPATH, f"//li[@role='option' and contains(., '{target_subnet_name}')]")
    page.click(subnet_option_xpath)
    page.click(locator.SUBMIT_BTN)

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_nic_name}']")
    success_element = page.wait_visibility_element(success_xpath)
    assert success_element.is_displayed()


def test_vm_create(logged_in_setup):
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

    name_input = page.wait_visibility_element(locator.NAME_INPUT)
    name_input.clear()

    if name_input.get_attribute("value") != "":
        name_input.send_keys(Keys.CONTROL + "a")
        name_input.send_keys(Keys.BACKSPACE)

    name_input.send_keys(target_vm_name)
    assert name_input.get_attribute("value") == target_vm_name
    
    element = driver.find_element(*locator.INSTANCE_BTN)
    driver.execute_script("arguments[0].click();", element)

    username_input = page.wait_visibility_element(locator.USERNAME_INPUT)
    username_input.send_keys(username)

    page.scroll_and_type(locator.PASSWORD_INPUT, password)
    page.scroll_and_type(locator.CONFIRM_PASSWORD_INPUT, confirm_password)

    page.click(locator.NETWORKING_TAB)
    page.click(locator.SUBNET_INPUT)
    subnet_option_xpath = (By.XPATH, f"//li[@role='option' and contains(., '{target_subnet_name}')]")
    page.click(subnet_option_xpath)

    page.click(locator.STORAGE_TAB)
    page.click(locator.BLK_STORAGE_INPUT)
    storage_option_xpath = (By.XPATH, f"//li[@role='option' and contains(., '{target_storage_name}')]")
    page.click(storage_option_xpath)

    page.click(locator.REVIEW_CREATE_TAB)
    page.click(locator.VM_FINAL_CREATE_BTN)

    info = page.wait_visibility_element(locator.VM_INFO_TITLE)
    assert info.is_displayed()

    page.click(locator.VM_BTN)

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_vm_name}']")
    success_element = page.wait_visibility_element(success_xpath)
    assert success_element.is_displayed()


def test_vm_edit(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)
    target_vm_edit_name = "vm-team03-e2etest-edit"

    page.click(locator.COMPUTE_BTN)
    page.click(locator.VM_BTN)

    page.wait_visibility_element(locator.VM_NAME)
    page.click(locator.VM_NAME)
    page.click(locator.VM_EDIT_BTN)

    name_input = page.wait_visibility_element(locator.NAME_INPUT)
    name_input.clear()

    if name_input.get_attribute("value") != "":
        name_input.send_keys(Keys.CONTROL + "a")
        name_input.send_keys(Keys.BACKSPACE)

    name_input.send_keys(target_vm_edit_name)
    assert name_input.get_attribute("value") == target_vm_edit_name

    save_btn = page.wait_visibility_element(locator.VM_SAVE_BTN)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    driver.execute_script("arguments[0].scrollIntoView({block: 'end'});", save_btn)
    page.click(save_btn)
    page.wait_visibility_element((By.XPATH, f"//*[text()='{target_vm_edit_name}']"))