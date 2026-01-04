import os
import pytest
from selenium.webdriver.common.keys import Keys
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from src.pages.login_page import LoginPage
from src.pages.base_page import BasePage
from src.utils import locator


load_dotenv()


@pytest.fixture(scope="session")
def driver():
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture(scope="session")
def logged_in_setup(driver):

    user_id = os.getenv("ECI_USERNAME")
    user_pw = os.getenv("ECI_PASSWORD")
    
    login_page = LoginPage(driver)
    
    driver.get("https://qatrack.elice.io/eci/home") 
    
    login_page.login(username=user_id, password_value=user_pw)
    
    yield driver


@pytest.fixture(autouse=True)
def go_to_main_after_test(driver):
    yield
    try:
        driver.get("https://qatrack.elice.io/eci/home")
    except Exception:
        pass


@pytest.fixture
def vnet_setup(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)
    target_vnet_name = "vnet-team03-e2etest"

    page.click(locator.NETWORK_BTN)
    page.click(locator.VNET_BTN)
    page.click(locator.VNET_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.NAME_INPUT)
    name_input.send_keys(Keys.CONTROL + "a")
    name_input.send_keys(Keys.BACKSPACE)
    name_input.send_keys(target_vnet_name)

    page.click(locator.SUBMIT_BTN)

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_vnet_name}']")
    page.wait_visibility_element(success_xpath)

    yield driver


@pytest.fixture
def subnet_setup(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)
    
    target_vnet_name = "vnet-team03-e2etest"
    target_subnet_name = "subnet-team03-e2etest"

    page.click(locator.NETWORK_BTN)
    page.click(locator.SUBNET_BTN)
    page.click(locator.SUBNET_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.NAME_INPUT)
    name_input.send_keys(Keys.CONTROL + "a")
    name_input.send_keys(Keys.BACKSPACE)
    name_input.send_keys(target_subnet_name)

    page.click(locator.VNET_DROPDOWN)
    vnet_option_xpath = (By.XPATH, f"//li[@role='option' and contains(., '{target_vnet_name}')]")
    page.click(vnet_option_xpath)    
    page.click(locator.SUBMIT_BTN)

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_subnet_name}']")
    page.wait_visibility_element(success_xpath)

    yield driver


@pytest.fixture
def nic_setup(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)
    target_subnet_name = "subnet-team03-e2etest"
    target_nic_name = "vm-team03-e2etest-nic"

    page.click(locator.NETWORK_BTN)
    page.click(locator.NIC_BTN)
    page.click(locator.NIC_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.NAME_INPUT)
    name_input.send_keys(Keys.CONTROL + "a")
    name_input.send_keys(Keys.BACKSPACE)
    name_input.send_keys(target_nic_name)


    page.click(locator.SUBNET_DROPDOWN)
    subnet_option_xpath = (By.XPATH, f"//li[@role='option' and contains(., '{target_subnet_name}')]")
    page.click(subnet_option_xpath)
    page.click(locator.SUBMIT_BTN)

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_nic_name}']")
    page.wait_visibility_element(success_xpath)


@pytest.fixture
def storage_setup(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)
    target_storage_name = "disk-team03-e2etest"

    page.click(locator.STORAGE_BTN)
    page.click(locator.BLK_STORAGE_BTN)
    page.click(locator.BLK_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.NAME_INPUT)
    name_input.send_keys(Keys.CONTROL + "a")
    name_input.send_keys(Keys.BACKSPACE)
    name_input.send_keys(target_storage_name)

    page.click(locator.DISK_DROPDOWN)
    page.click(locator.IMAGE_OPTION)
    page.click(locator.SUBMIT_BTN)

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_storage_name}']")
    page.wait_visibility_element(success_xpath)


@pytest.fixture
def test_vm_create(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)
    target_vm_name = "vm-team03-e2etest-2"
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
    name_input.send_keys(Keys.CONTROL + "a")
    name_input.send_keys(Keys.BACKSPACE)
    name_input.send_keys(target_vm_name)
    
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

    page.wait_visibility_element(locator.VM_INFO_TITLE)

    page.click(locator.VM_BTN)

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_vm_name}']")
    page.wait_visibility_element(success_xpath)