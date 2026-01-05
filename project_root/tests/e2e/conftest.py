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
def hybrid_test_setup(api_client, logged_in_setup):
    return {
        'api': api_client,
        'driver': logged_in_setup
    }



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
def subnet_setup(vnet_setup):
    driver = vnet_setup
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
    target_nic_name = "nic-team03-e2etest"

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
