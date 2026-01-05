from selenium.webdriver.support.ui import WebDriverWait
from src.pages.network_page import PublicIpListPage
from src.pages.base_page import BasePage
from src.utils import locator
import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from datetime import datetime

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
    print("Created Public IP candidates:", new_ips)

    created_ip = None

    for ip in new_ips:
        pip_list.open_detail_by_ip(ip)

     
        detail_ip = base.wait_visibility_element(locator.PIP_DETAIL_IP).text.strip()

        if detail_ip == ip:
            created_ip = ip
            break

    assert created_ip is not None, \
        "⛔test_sg_005_pip_create_to_delete, 생성한 공인 IP 상세 진입 실패"



    base.click(locator.EDIT_BTN)
    # edit_title = base.wait_visibility_element(locator.EDIT_PIP_TITLE)
    # assert "공인 IP 편집" in edit_title.text

    # combo = base.wait_visibility_element(locator.NIC_COMBOBOX)
    # assert combo.is_displayed(), "⛔test_sg_005_pip_create_to_delete, 선택 UI가 렌더링되지 않음"

    # label = base.wait_visibility_element(locator.NIC_LABEL)
    # assert "연결된 네트워크 인터페이스" in label.text, \
    #     "⛔test_sg_005_pip_create_to_delete, 수정화면에서 NIC 라벨 텍스트 오류"

    
    base.click(locator.CANCEL_PIP_BTN)

    # nic_value = base.wait_visibility_element(locator.CONNECTED_NICVALUE).text
    # assert nic_value == "-", "⛔test_sg_005_pip_create_to_delete, 연결된 NIC 현황 조회 오류"


    base.click(locator.DELETE_BTN)
    base.click(locator.DELETE_CONFIRM_BTN)

    WebDriverWait(driver, 10).until(lambda _: created_ip not in pip_list.get_all_public_ips())

    after_delete_ips = pip_list.get_all_public_ips()

    assert created_ip not in after_delete_ips, \
        "⛔test_sg_005_pip_create_to_delete, 공인 IP 삭제 실패"

   
@pytest.mark.e2e
def test_sg_006_vnet_create_to_delete(logged_in_setup):
    driver = logged_in_setup
    base = BasePage(driver)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    target_vnet_name = f"vnet-team03-e2etest-{ts}"
    edited_vnet_name = target_vnet_name + "-edited"

    base.click(locator.NT_MENU)
    base.click(locator.vnet_menu)
    base.click(locator.VNET_CREATE_BTN)
    base.wait_visibility_element(locator.NAME_INPUT)
    base.click(locator.NAME_INPUT)
    base.send_keys(locator.NAME_INPUT, target_vnet_name)
    base.click(locator.SUBMIT_BTN)

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH,f"//td[normalize-space()='{target_vnet_name}']")))

    created_vnet = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH,f"//td[normalize-space()='{target_vnet_name}']")))
    created_vnet.click()
    base.wait_visibility_element(locator.EDIT_BTN)
    base.click(locator.EDIT_BTN)
    base.wait_visibility_element(locator.NAME_INPUT)
    base.click(locator.NAME_INPUT)
    base.send_keys(locator.NAME_INPUT, edited_vnet_name)
    base.click(locator.SAVE_SUBMIT_BTN)

    WebDriverWait(driver, 10).until(
    lambda d: d.find_element(*locator.DETAIL_NAME).text.strip() == edited_vnet_name)

    
    base.click(locator.DELETE_BTN)
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((
        By.XPATH, "//div[@role='dialog']")))
    base.click(locator.DELETE_CONFIRM_BTN)

    WebDriverWait(driver, 10).until_not(
    EC.presence_of_element_located((By.XPATH, f"//td[normalize-space()='{edited_vnet_name}']")))
    elements = driver.find_elements(By.XPATH, f"//td[normalize-space()='{edited_vnet_name}']")
    assert len(elements) == 0, "⛔test_sg_006_vnet_create_to_delete, 가상 네트워크 삭제 실패"
  

@pytest.mark.e2e    
def test_sg_007_subnet_create_to_delete(logged_in_setup):

    driver = logged_in_setup
    base = BasePage(driver)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    target_vnet_name = f"vnet-team03-e2etest-{ts}"
    target_subnet_name = f"subnet-team03-e2etest-{ts}"
    edited_subnet_name = target_subnet_name + "-edited"

    base.click(locator.NT_MENU)
    base.click(locator.vnet_menu)
    base.click(locator.VNET_CREATE_BTN)
    base.wait_visibility_element(locator.NAME_INPUT)
    base.click(locator.NAME_INPUT)
    base.wait_visibility_element(locator.NAME_INPUT)
    base.send_keys(locator.NAME_INPUT, target_vnet_name)
    base.click(locator.SUBMIT_BTN)

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH,f"//td[normalize-space()='{target_vnet_name}']")))

    created_vnet = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH,f"//td[normalize-space()='{target_vnet_name}']")))


    base.click(locator.NETWORK_BTN)
    base.click(locator.SUBNET_BTN)
    base.click(locator.SUBNET_CREATE_BTN)

    base.wait_visibility_element(locator.NAME_INPUT)
    base.send_keys(locator.NAME_INPUT, target_subnet_name)

    WebDriverWait(driver, 5).until(lambda d: d.find_element(*locator.NAME_INPUT)
                                   .get_attribute("value") == target_subnet_name)

    combo = base.wait_visibility_element(locator.COMBOBOX)

    combo.click()

    combo.send_keys(target_vnet_name)

    option = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((
            By.XPATH,f"//li[@role='option' and contains(., '{target_vnet_name}')]")))

    option.click() 

    WebDriverWait(driver, 10).until(lambda d: target_vnet_name in 
                                    d.find_element(*locator.VNET_COMBO_INPUT).get_attribute("value"))

    base.click(locator.SUBMIT_BTN)

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_subnet_name}']")
    base.wait_visibility_element(success_xpath)

    created_subnet = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH,f"//td[normalize-space()='{target_subnet_name}']")))
    created_subnet.click()
    base.wait_visibility_element(locator.EDIT_BTN)
    base.click(locator.EDIT_BTN)
    base.wait_visibility_element(locator.NAME_INPUT)
    base.click(locator.NAME_INPUT)
    base.send_keys(locator.NAME_INPUT, edited_subnet_name)
    base.click(locator.SAVE_SUBMIT_BTN)

    WebDriverWait(driver, 10).until(
    lambda d: d.find_element(*locator.DETAIL_NAME).text.strip() == edited_subnet_name)

    
    base.click(locator.DELETE_BTN)
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((
        By.XPATH, "//div[@role='dialog']")))
    base.click(locator.DELETE_CONFIRM_BTN)

    WebDriverWait(driver, 10).until_not(
    EC.presence_of_element_located((By.XPATH, f"//td[normalize-space()='{edited_subnet_name}']")))
    elements = driver.find_elements(By.XPATH, f"//td[normalize-space()='{edited_subnet_name}']")
    assert len(elements) == 0, "⛔test_sg_007_subnet_edit_to_delete, 서브넷 삭제 실패"

    base.click(locator.vnet_menu)
    created_vnet = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH,f"//td[normalize-space()='{target_vnet_name}']")))
    created_vnet.click()
    base.click(locator.DELETE_BTN)
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((
        By.XPATH, "//div[@role='dialog']")))
    base.click(locator.DELETE_CONFIRM_BTN)    

    WebDriverWait(driver, 10).until_not(
    EC.presence_of_element_located((By.XPATH, f"//td[normalize-space()='{target_vnet_name}']")))
    elements = driver.find_elements(By.XPATH, f"//td[normalize-space()='{target_vnet_name}']")
    assert len(elements) == 0, "⛔test_sg_006_vnet_create_to_delete, 가상 네트워크 삭제 실패"


@pytest.mark.e2e
def test_sg_008_nic_create_to_delete(logged_in_setup):
    driver = logged_in_setup
    base = BasePage(driver)

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    target_vnet_name = f"vnet-team03-e2etest-{ts}"
    target_subnet_name = f"subnet-team03-e2etest-{ts}"
    target_nic_name = f"nic-team03-e2etest-{ts}"
    edited_nic_name = f"{target_nic_name}-edited"


    base.click(locator.NT_MENU)
    base.click(locator.vnet_menu)
    base.click(locator.VNET_CREATE_BTN)
    base.wait_visibility_element(locator.NAME_INPUT)
    base.click(locator.NAME_INPUT)
    base.send_keys(locator.NAME_INPUT, target_vnet_name)
    base.click(locator.SUBMIT_BTN)

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH,f"//td[normalize-space()='{target_vnet_name}']")))


    base.click(locator.NETWORK_BTN)
    base.click(locator.SUBNET_BTN)
    base.click(locator.SUBNET_CREATE_BTN)

    base.wait_visibility_element(locator.NAME_INPUT)
    base.send_keys(locator.NAME_INPUT, target_subnet_name)
    WebDriverWait(driver, 5).until(lambda d: d.find_element(*locator.NAME_INPUT)
                                   .get_attribute("value") == target_subnet_name)

    combo = base.wait_visibility_element(locator.COMBOBOX)

    combo.click()

    combo.send_keys(target_vnet_name)

    option = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((
            By.XPATH,f"//li[@role='option' and contains(., '{target_vnet_name}')]")))

    option.click() 

    WebDriverWait(driver, 10).until(lambda d: target_vnet_name in
                                    d.find_element(*locator.VNET_COMBO_INPUT).get_attribute("value"))

    base.click(locator.SUBMIT_BTN)

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_subnet_name}']")
    base.wait_visibility_element(success_xpath)

    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((
       By.XPATH,f"//td[normalize-space()='{target_subnet_name}']")))


    base.click(locator.NIC_BTN)
    base.click(locator.NIC_CREATE_BTN)
    base.wait_visibility_element(locator.NAME_INPUT)
    base.send_keys(locator.NAME_INPUT, target_nic_name)
    WebDriverWait(driver, 5).until(lambda d: d.find_element(*locator.NAME_INPUT)
                                   .get_attribute("value") == target_nic_name)


    combo = base.wait_visibility_element(locator.COMBOBOX)

    combo.click()

    combo.send_keys(target_subnet_name)

    option = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((
            By.XPATH,f"//li[@role='option' and contains(., '{target_subnet_name}')]")))

    option.click() 

    WebDriverWait(driver, 10).until(lambda d: target_subnet_name in 
                                    d.find_element(*locator.SUBNET_SELECT_VALUE).get_attribute("value"))

    base.click(locator.SUBMIT_BTN)


    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, f"//td[normalize-space()='{target_nic_name}']")))


    driver.find_element(By.XPATH, f"//td[normalize-space()='{target_nic_name}']").click()
    base.wait_visibility_element(locator.EDIT_BTN)
    base.click(locator.EDIT_BTN)
    base.wait_visibility_element(locator.NAME_INPUT)
    base.click(locator.NAME_INPUT)
    base.send_keys(locator.NAME_INPUT, edited_nic_name)
    base.click(locator.SAVE_SUBMIT_BTN)

    WebDriverWait(driver, 15).until(
        lambda d: d.find_element(*locator.DETAIL_NAME).text.strip() == edited_nic_name)

    base.click(locator.DELETE_BTN)
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.XPATH, "//div[@role='dialog']")))
    base.click(locator.DELETE_CONFIRM_BTN)

    WebDriverWait(driver, 15).until_not(
        EC.presence_of_element_located((By.XPATH, f"//td[normalize-space()='{edited_nic_name}']")))


    base.click(locator.SUBNET_BTN)
    driver.find_element(By.XPATH, f"//td[normalize-space()='{target_subnet_name}']").click()
    base.click(locator.DELETE_BTN)
    base.click(locator.DELETE_CONFIRM_BTN)

    WebDriverWait(driver, 15).until_not(
        EC.presence_of_element_located((By.XPATH, f"//td[normalize-space()='{target_subnet_name}']")))

    base.click(locator.vnet_menu)
    driver.find_element(By.XPATH, f"//td[normalize-space()='{target_vnet_name}']").click()
    base.click(locator.DELETE_BTN)
    base.click(locator.DELETE_CONFIRM_BTN)

    WebDriverWait(driver, 15).until_not(
        EC.presence_of_element_located((By.XPATH, f"//td[normalize-space()='{target_vnet_name}']")))
