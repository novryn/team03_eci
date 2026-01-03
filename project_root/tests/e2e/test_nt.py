from selenium.webdriver.support.ui import WebDriverWait
from src.pages.network_page import PublicIpListPage
from src.pages.base_page import BasePage
from src.utils import locator
from selenium.webdriver.common.keys import Keys
import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

@pytest.mark.e2e
@pytest.mark.lifecycle
def test_sg_005_pip_create_to_delete(logged_in_setup):
    driver = logged_in_setup
    base = BasePage(driver)

    base.click(locator.NETWORK_BTN)
    base.click(locator.PIP_BTN)

    pip_list = PublicIpListPage(driver)
    before_ips = pip_list.get_all_public_ips()

    base.click(locator.CREATE_PIP_BTN)
    WebDriverWait(driver, 10).until(
        lambda d: d.find_element(*locator.ZONE_HIDDEN_INPUT).get_attribute("value") != "")
    base.click(locator.SUBMIT_PIP_BTN)

    WebDriverWait(driver, 10).until(lambda d: len(d.find_elements(*locator.PIP_TABLE_ROWS)) > 0)

    WebDriverWait(driver, 10).until(lambda _: len(pip_list.get_all_public_ips() - before_ips) >= 1)

    after_ips = pip_list.get_all_public_ips()
    new_ips = after_ips - before_ips

    assert len(new_ips) >= 1, "⛔test_sg_005_pip_create_to_delete, 공인 IP 생성 실패"
    print("Created Public IP:", new_ips)

    created_ip = new_ips.pop()
    assert "." in created_ip, "⛔test_sg_005_pip_create_to_delete, 생성된 IP 탐지 실패"
    

    pip_list.open_detail_by_ip(created_ip)

    base.click(locator.EDIT_PIP_BTN)

    combo = base.wait_visibility_element(locator.NIC_COMBOBOX)
    ActionChains(driver).move_to_element(combo).click().perform()
    combo.send_keys("team03_CI_VM-nic (192.168.0.3)")
    driver.execute_script("""
    arguments[0].dispatchEvent(new KeyboardEvent('keydown', {'key':'Enter'}));""", combo)

    WebDriverWait(driver, 5).until(lambda d: combo.get_attribute("value") != "")
    
    base.click(locator.SUBMIT_PIP_BTN)

    value_el = base.wait_visibility_element(locator.CONNECTED_NIC)
    assert value_el.text.strip() == "team03_CI_VM-nic (192.168.0.3)",\
        "⛔test_sg_005_pip_create_to_delete, NIC 연결 실패"


    base.click(locator.EDIT_PIP_BTN)

    combo = base.wait_visibility_element(locator.NIC_COMBOBOX)
    combo.click()

    combo.send_keys(Keys.CONTROL, "a")
    combo.send_keys(Keys.BACKSPACE)

    WebDriverWait(driver, 5).until(lambda d: combo.get_attribute("value") == "")

    base.click(locator.SUBMIT_PIP_BTN)

    value_el = base.wait_visibility_element(locator.CONNECTED_NIC)
    assert value_el.text.strip() == "-", "⛔test_sg_005_pip_create_to_delete, NIC 연결 해제 실패"

    base.click(locator.DELETE_PIP_BTN)
    base.click(locator.DELETE_CONFIRM_BTN)

    WebDriverWait(driver, 10).until(lambda _: created_ip not in pip_list.get_all_public_ips())

    after_delete_ips = pip_list.get_all_public_ips()

    assert created_ip not in after_delete_ips, \
        "⛔test_sg_005_pip_create_to_delete, 공인 IP 삭제 실패"

   
