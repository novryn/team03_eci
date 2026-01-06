import pytest
import time
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from src.pages.network_page import PublicIpListPage
from src.pages.base_page import BasePage
from src.utils import locator
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from datetime import datetime
from src.pages.object_page import ObjectPage


@pytest.mark.e2e
def test_sc_009_cluster_crud(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)

    test_name = "test_sc_012_cluster_crud"

    suffix = int(time.time())
    cluster_name = f"team03-e2e-test-cluster-{suffix}"
    updated_cluster_name = f"{cluster_name}-2"

    availability_zone = "gov-central-01-a"
    instance_type = "G-NBTHS-1440"

    def row_tr(name: str):
        return (By.XPATH, locator.VC_ROW_BY_NAME_XPATH.format(name))

    def go_vc_list():
        page.click(locator.COMPUTE_BTN)
        page.click(locator.COMPUTE_DASHBOARD_BTN) 
        page.click(locator.VIRTUAL_CLUSTER_BTN)
        page.wait_visibility_element(locator.VC_CREATE_BTN)

    go_vc_list()
    assert "/eci/compute/virtual-cluster" in page.current_url(), \
        f"⛔ {test_name} - 가상 클러스터 목록 진입 실패"

    page.click(locator.VC_CREATE_BTN)

    page.clear_and_type(locator.VC_NAME_INPUT, cluster_name)

    page.click(locator.VC_AZ_DROPDOWN)
    page.click((By.XPATH, locator.VC_AZ_OPTION_XPATH.format(availability_zone)))
    page.click((By.XPATH, locator.VC_INSTANCE_ROW_XPATH.format(instance_type)))

    page.click(locator.SUBMIT_BTN)
    page.wait_url_contains("/eci/compute/virtual-cluster/")

    go_vc_list()
    page.wait_visibility_element(row_tr(cluster_name))

    page.click(row_tr(cluster_name))
    page.wait_url_contains("/eci/compute/virtual-cluster/")

    page.click(locator.VC_EDIT_BTN)

    page.clear_and_type(locator.VC_NAME_INPUT, updated_cluster_name)

    page.click(locator.VC_SAVE_BTN)

    saved_name = page.wait_visibility_element(
        locator.VC_NAME_INPUT
    ).get_attribute("value")
    assert saved_name == updated_cluster_name, \
        f"⛔ {test_name} - 클러스터 수정 실패"

    go_vc_list()
    page.wait_visibility_element(row_tr(updated_cluster_name))

    page.click(row_tr(updated_cluster_name))
    page.wait_url_contains("/eci/compute/virtual-cluster/")

    page.click(locator.VC_DELETE_BTN)
    page.wait_visibility_element(locator.VC_DELETE_MODAL)

    page.click(locator.VC_DELETE_CHECKBOX_LABEL)
    page.click(locator.VC_MODAL_DELETE_BTN)

    go_vc_list()
    page.wait_invisible(row_tr(updated_cluster_name))


@pytest.mark.e2e
def test_sg_010_pip_view_edit_delete(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)
    pip_list = PublicIpListPage(driver)
    availability_zone = "gov-central-01-a"

    page.click(locator.NETWORK_BTN)
    page.click(locator.PIP_BTN)

    initial_count = pip_list.get_row_count(locator.ALL_IP_ROWS)

    page.click(locator.CREATE_PIP_BTN)
    page.click(locator.VC_AZ_DROPDOWN)
    page.click((By.XPATH, locator.VC_AZ_OPTION_XPATH.format(availability_zone)))
    page.click(locator.SUBMIT_BTN)

    page.wait.until(lambda d: page.get_row_count(locator.ALL_IP_ROWS) > initial_count)
    created_ip = page.get_last_row_ip(locator.LAST_IP_TEXT)

    pip_list.open_detail_by_ip(created_ip)

    page.click(locator.EDIT_BTN)
    page.click(locator.CANCEL_PIP_BTN)
    page.click(locator.DELETE_BTN)
    page.click(locator.DELETE_CONFIRM_BTN)
    
    WebDriverWait(driver, 10).until(
    lambda d: "/public_ip/" not in d.current_url or d.current_url.endswith("/public_ip"))

    WebDriverWait(driver, 10).until(
    lambda _: created_ip not in pip_list.get_all_public_ips())

    print(f"삭제 대상 IP: {created_ip}")
    
    WebDriverWait(driver, 10).until(
        lambda _: created_ip not in pip_list.get_all_public_ips())
    
    assert created_ip not in pip_list.get_all_public_ips(), \
        "⛔test_sg_013_pip_view_edit_delete, UI에서 삭제 확인 실패"
    
   
@pytest.mark.e2e
def test_sg_011_vnet_create_to_delete(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    target_vnet_name = f"vnet-team03-e2etest-{ts}"
    edited_vnet_name = target_vnet_name + "-edited"

    page.click(locator.NT_MENU)
    page.click(locator.vnet_menu)
    page.click(locator.VNET_CREATE_BTN)
    page.wait_visibility_element(locator.NAME_INPUT)
    page.click(locator.NAME_INPUT)
    page.clear_and_type(locator.NAME_INPUT, target_vnet_name)
    page.click(locator.SUBMIT_BTN)

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH,f"//td[normalize-space()='{target_vnet_name}']")))

    created_vnet = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH,f"//td[normalize-space()='{target_vnet_name}']")))
    created_vnet.click()
    page.wait_visibility_element(locator.EDIT_BTN)
    page.click(locator.EDIT_BTN)
    page.wait_visibility_element(locator.NAME_INPUT)
    page.click(locator.NAME_INPUT)
    page.clear_and_type(locator.NAME_INPUT, edited_vnet_name)
    page.click(locator.SAVE_SUBMIT_BTN)

    WebDriverWait(driver, 10).until(
    lambda d: d.find_element(*locator.DETAIL_NAME).text.strip() == edited_vnet_name)

    page.click(locator.DELETE_BTN)
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((
        By.XPATH, "//div[@role='dialog']")))
    page.click(locator.DELETE_CONFIRM_BTN)

    WebDriverWait(driver, 10).until_not(
    EC.presence_of_element_located((By.XPATH, f"//td[normalize-space()='{edited_vnet_name}']")))
    elements = driver.find_elements(By.XPATH, f"//td[normalize-space()='{edited_vnet_name}']")
    assert len(elements) == 0, "⛔test_sg_014_vnet_create_to_delete, 가상 네트워크 삭제 실패"
  

@pytest.mark.e2e    
def test_sg_012_subnet_create_to_delete(logged_in_setup):

    driver = logged_in_setup
    page = BasePage(driver)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    target_vnet_name = f"vnet-team03-e2etest-{ts}"
    target_subnet_name = f"subnet-team03-e2etest-{ts}"
    edited_subnet_name = target_subnet_name + "-edited"

    page.click(locator.NT_MENU)
    page.click(locator.vnet_menu)
    page.click(locator.VNET_CREATE_BTN)
    page.wait_visibility_element(locator.NAME_INPUT)
    page.click(locator.NAME_INPUT)
    page.wait_visibility_element(locator.NAME_INPUT)
    page.clear_and_type(locator.NAME_INPUT, target_vnet_name)
    page.click(locator.SUBMIT_BTN)

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH,f"//td[normalize-space()='{target_vnet_name}']")))

    created_vnet = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH,f"//td[normalize-space()='{target_vnet_name}']")))

    page.click(locator.NETWORK_BTN)
    page.click(locator.SUBNET_BTN)
    page.click(locator.SUBNET_CREATE_BTN)

    page.wait_visibility_element(locator.NAME_INPUT)
    page.clear_and_type(locator.NAME_INPUT, target_subnet_name)

    WebDriverWait(driver, 5).until(lambda d: d.find_element(*locator.NAME_INPUT)
                                   .get_attribute("value") == target_subnet_name)
    combo = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located(locator.VNET_COMBO_INPUT))
    combo.click()

    driver.execute_script("arguments[0].value = '';", combo)
    combo.click()
    combo.send_keys(target_vnet_name)

    option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, f"//li[@role='option' and contains(text(), '{target_vnet_name}')]")))
    option.click()
    form_title = driver.find_element(By.XPATH, "//h6[contains(text(), '서브넷 생성')]")
    form_title.click()

    WebDriverWait(driver, 10).until(lambda d: target_vnet_name in 
                                    d.find_element(*locator.VNET_COMBO_INPUT).get_attribute("value"))
    
    page.click(locator.SUBMIT_BTN)

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_subnet_name}']")
    page.wait_visibility_element(success_xpath)

    created_subnet = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH,f"//td[normalize-space()='{target_subnet_name}']")))
    created_subnet.click()
    page.wait_visibility_element(locator.EDIT_BTN)
    page.click(locator.EDIT_BTN)
    page.wait_visibility_element(locator.NAME_INPUT)
    page.click(locator.NAME_INPUT)
    page.clear_and_type(locator.NAME_INPUT, edited_subnet_name)
    page.click(locator.SAVE_SUBMIT_BTN)

    WebDriverWait(driver, 10).until(
    lambda d: d.find_element(*locator.DETAIL_NAME).text.strip() == edited_subnet_name)

    page.click(locator.DELETE_BTN)
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((
        By.XPATH, "//div[@role='dialog']")))
    page.click(locator.DELETE_CONFIRM_BTN)

    WebDriverWait(driver, 10).until_not(
    EC.presence_of_element_located((By.XPATH, f"//td[normalize-space()='{edited_subnet_name}']")))
    elements = driver.find_elements(By.XPATH, f"//td[normalize-space()='{edited_subnet_name}']")
    assert len(elements) == 0, "⛔test_sg_015_subnet_edit_to_delete, 서브넷 삭제 실패"

    page.click(locator.vnet_menu)
    created_vnet = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH,f"//td[normalize-space()='{target_vnet_name}']")))
    created_vnet.click()
    page.click(locator.DELETE_BTN)
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((
        By.XPATH, "//div[@role='dialog']")))
    page.click(locator.DELETE_CONFIRM_BTN)    

    WebDriverWait(driver, 10).until_not(
    EC.presence_of_element_located((By.XPATH, f"//td[normalize-space()='{target_vnet_name}']")))
    elements = driver.find_elements(By.XPATH, f"//td[normalize-space()='{target_vnet_name}']")
    assert len(elements) == 0, "⛔test_sg_015_vnet_create_to_delete, 가상 네트워크 삭제 실패"


@pytest.mark.e2e
def test_sg_013_nic_create_to_delete(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    target_vnet_name = f"vnet-team03-e2etest-{ts}"
    target_subnet_name = f"subnet-team03-e2etest-{ts}"
    target_nic_name = f"nic-team03-e2etest-{ts}"
    edited_nic_name = f"{target_nic_name}-edited"

    page.click(locator.NT_MENU)
    page.click(locator.vnet_menu)
    page.click(locator.VNET_CREATE_BTN)
    page.wait_visibility_element(locator.NAME_INPUT)
    page.click(locator.NAME_INPUT)
    page.clear_and_type(locator.NAME_INPUT, target_vnet_name)
    page.click(locator.SUBMIT_BTN)

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH,f"//td[normalize-space()='{target_vnet_name}']")))

    page.click(locator.NETWORK_BTN)
    page.click(locator.SUBNET_BTN)
    page.click(locator.SUBNET_CREATE_BTN)

    page.wait_visibility_element(locator.NAME_INPUT)
    page.clear_and_type(locator.NAME_INPUT, target_subnet_name)
    WebDriverWait(driver, 5).until(lambda d: d.find_element(*locator.NAME_INPUT)
                                .get_attribute("value") == target_subnet_name)

    combo = page.wait_visibility_element(locator.VNET_COMBO_INPUT)
    combo.click()
    combo.send_keys(target_vnet_name)

    option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((
            By.XPATH, f"//li[@role='option' and contains(., '{target_vnet_name}')]")))
    option.click()

    form_title = driver.find_element(By.XPATH, "//h6[contains(text(), '서브넷 생성')]")
    form_title.click()

    submit_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(locator.SUBMIT_BTN))
    submit_btn.click()

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{target_subnet_name}']")
    page.wait_visibility_element(success_xpath)

    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((
    By.XPATH, f"//td[normalize-space()='{target_subnet_name}']")))
 
    page.click(locator.NIC_BTN)
    page.click(locator.NIC_CREATE_BTN)
    page.wait_visibility_element(locator.NAME_INPUT)
    page.clear_and_type(locator.NAME_INPUT, target_nic_name)
    WebDriverWait(driver, 5).until(lambda d: d.find_element(*locator.NAME_INPUT)
                                .get_attribute("value") == target_nic_name)

    select_box = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(locator.SUBNET_SELECT_VALUE))
    select_box.click()

    option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((
            By.XPATH, f"//li[@role='option' and contains(., '{target_subnet_name}')]")))
    option.click()

    form_title = driver.find_element(By.XPATH, "//h6[contains(text(), '네트워크 인터페이스 생성')]")
    form_title.click()

    submit_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(locator.SUBMIT_BTN))
    submit_btn.click()

    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.XPATH, f"//td[normalize-space()='{target_nic_name}']")))

    driver.find_element(By.XPATH, f"//td[normalize-space()='{target_nic_name}']").click()
    page.wait_visibility_element(locator.EDIT_BTN)
    page.click(locator.EDIT_BTN)
    page.wait_visibility_element(locator.NAME_INPUT)
    page.click(locator.NAME_INPUT)
    page.clear_and_type(locator.NAME_INPUT, edited_nic_name)
    page.click(locator.SAVE_SUBMIT_BTN)

    WebDriverWait(driver, 15).until(
        lambda d: d.find_element(*locator.DETAIL_NAME).text.strip() == edited_nic_name)

    page.click(locator.DELETE_BTN)
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.XPATH, "//div[@role='dialog']")))
    page.click(locator.DELETE_CONFIRM_BTN)

    WebDriverWait(driver, 15).until_not(
        EC.presence_of_element_located((By.XPATH, f"//td[normalize-space()='{edited_nic_name}']")))

    page.click(locator.SUBNET_BTN)
    subnet_row = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located(
        (By.XPATH, f"//td[normalize-space()='{target_subnet_name}']")))
    subnet_row.click()
    page.click(locator.DELETE_BTN)
    page.click(locator.DELETE_CONFIRM_BTN)

    WebDriverWait(driver, 15).until_not(
        EC.presence_of_element_located((
            By.XPATH, f"//td[normalize-space()='{target_subnet_name}']")))

    page.click(locator.vnet_menu)
    driver.find_element(By.XPATH, f"//td[normalize-space()='{target_vnet_name}']").click()
    page.click(locator.DELETE_BTN)
    page.click(locator.DELETE_CONFIRM_BTN)

    WebDriverWait(driver, 15).until_not(
        EC.presence_of_element_located((By.XPATH, f"//td[normalize-space()='{target_vnet_name}']")))


@pytest.mark.e2e
def test_sc_014_blk_storage_edit_delete(logged_in_setup, storage_setup):
    driver = logged_in_setup
    page = BasePage(driver)

    original_name = "disk-team03-e2etest"
    updated_name = "team03_e2e_edit"

    page.click(locator.STORAGE_BTN)
    page.click(locator.BLK_STORAGE_BTN)

    blk_xpath = (By.XPATH, f"//tbody/tr/td[text()='{original_name}']")
    page.click(blk_xpath)

    page.click(locator.EDIT_BTN)

    page.clear_and_type(locator.NAME_INPUT, updated_name)
    page.click(locator.SAVE_BTN)

    title_elem = page.wait_visibility_element(
        (By.XPATH, f"//h5[normalize-space()='{updated_name}']")
    )
    assert title_elem.text == updated_name, \
        f"⛔ test_sc_017_blk_storage_edit_delete - 블록스토리지 수정 실패 (기대: {updated_name})"

    page.click(locator.DELETE_BTN)
    page.wait_visibility_element((By.XPATH, "//div[@role='dialog']"))
    page.click(locator.DELETE_CONFIRM_BTN)

    assert "/block-storage/block-storage" in page.current_url(), \
        "⛔ test_sc_017_blk_storage_edit_delete - 블록스토리지 삭제 실패"


@pytest.mark.e2e
def test_sc_015_snapshot_crud(logged_in_setup, storage_setup):
    driver = logged_in_setup
    page = BasePage(driver)

    snapshot_name = "team03_e2e"
    updated_snapshot_name = "team03_e2e_edit"

    page.click(locator.STORAGE_BTN)
    page.click(locator.SNAP_BTN)

    page.click(locator.SNAP_CREATE_BTN)
    driver.refresh()

    page.clear_and_type(locator.NAME_INPUT, snapshot_name)
    page.click(locator.SNAP_BLK)
    page.click(locator.SNAP_BLK_OPTION)
    page.click(locator.SUBMIT_BTN)
    
    page.wait_url_contains("/eci/block-storage/snapshot")

    assert "/block-storage/snapshot" in page.current_url(), \
        "⛔ test_sc_018_snapshot_crud - 스냅샷 생성 실패"

    success_xpath = (By.XPATH, f"//tbody/tr/td[text()='{snapshot_name}']")
    page.wait_visibility_element(success_xpath)

    page.click(success_xpath)

    page.click(locator.EDIT_BTN)
    page.clear_and_type(locator.NAME_INPUT, updated_snapshot_name)
    page.click(locator.SAVE_BTN)

    title = page.wait_visibility_element(
        (By.XPATH, f"//h5[normalize-space()='{updated_snapshot_name}']")
    )
    assert title.text == updated_snapshot_name, \
        f"⛔ test_sc_018_snapshot_crud - 스냅샷 수정 실패 (기대: {updated_snapshot_name})"

    page.click(locator.DELETE_BTN)
    page.wait_visibility_element((By.XPATH, "//div[@role='dialog']"))
    page.click(locator.DELETE_CONFIRM_BTN)

    page.wait.until_not(
        lambda d: d.find_elements(By.XPATH, f"//td[text()='{updated_snapshot_name}']")
    )

    assert "/block-storage/snapshot" in page.current_url(), \
        "⛔ test_sc_018_snapshot_crud - 스냅샷 삭제 실패"
    
    page.click(locator.STORAGE_BTN)
    page.click(locator.BLK_STORAGE_BTN)
    blk_xpath = (By.XPATH, "//tbody/tr/td[text()='disk-team03-e2etest']")
    page.click(blk_xpath)
    page.click(locator.DELETE_BTN)
    page.wait_visibility_element((By.XPATH, "//div[@role='dialog']"))
    page.click(locator.DELETE_CONFIRM_BTN)

    assert "/block-storage/block-storage" in page.current_url(), \
        "⛔ test_sc_017_blk_storage_edit_delete - 블록스토리지 삭제 실패"


@pytest.mark.e2e
def test_sc_016_scheduler_crud(logged_in_setup, storage_setup):
    driver = logged_in_setup
    page = BasePage(driver)

    scheduler_name = "team03_e2e"
    updated_scheduler_name = "team03_e2e_edit"
    updated_cron_expr = "1 2 * * *"
    updated_max_snapshot = "10"

    page.click(locator.STORAGE_BTN)
    page.click(locator.SCHEDULER_BTN)

    page.click(locator.SCHEDULER_CREATE_BTN)

    page.clear_and_type(locator.NAME_INPUT, scheduler_name)

    page.click(locator.SNAP_BLK)
    page.click(locator.SNAP_BLK_OPTION)

    page.click(locator.SUBMIT_BTN)
    page.wait_url_contains("/block-storage/snapshot-scheduler")

    assert "/block-storage/snapshot-scheduler" in page.current_url(), \
        "⛔ test_sc_019_scheduler_crud - 스냅샷 스케줄러 생성 실패"

    scheduler_row = (By.XPATH, f"//tbody/tr/td[text()='{scheduler_name}']")
    page.wait_visibility_element(scheduler_row)

    page.click(scheduler_row)

    page.click(locator.EDIT_BTN)

    page.clear_and_type(locator.NAME_INPUT, updated_scheduler_name)
    page.clear_and_type(locator.CRON_INPUT, updated_cron_expr)
    page.clear_and_type(locator.MAX_INPUT, updated_max_snapshot)

    page.click(locator.SAVE_BTN)

    title = page.wait_visibility_element(
        (By.XPATH, f"//h5[normalize-space()='{updated_scheduler_name}']")
    )
    assert title.is_displayed(), \
        "⛔ test_sc_019_scheduler_crud - 스케줄러 상세 타이틀 미표시"

    assert title.text == updated_scheduler_name, \
        "⛔ test_sc_019_scheduler_crud - 스케줄러 이름 수정 실패"

    cron_input = page.wait_visibility_element(locator.EDIT_CRON)
    assert cron_input.text.strip() == updated_cron_expr, \
        f"⛔ cron 수정 실패 (기대: {updated_cron_expr}, 실제: {cron_input.text})"

    max_input = page.wait_visibility_element(locator.EDIT_MAX)
    assert max_input.text.strip() == updated_max_snapshot, \
        "⛔ 최대 스냅샷 수 수정 실패"

    page.click(locator.DELETE_BTN)
    page.wait_visibility_element((By.XPATH, "//div[@role='dialog']"))
    page.click(locator.DELETE_CONFIRM_BTN)

    page.wait.until_not(
        lambda d: d.find_elements(By.XPATH, f"//td[text()='{updated_scheduler_name}']")
    )

    assert "/block-storage/snapshot-scheduler" in page.current_url(), \
        "⛔ test_sc_019_scheduler_crud - 스냅샷 스케줄러 삭제 실패"
    
    page.click(locator.STORAGE_BTN)
    page.click(locator.BLK_STORAGE_BTN)
    blk_xpath = (By.XPATH, "//tbody/tr/td[text()='disk-team03-e2etest']")
    page.click(blk_xpath)
    page.click(locator.DELETE_BTN)
    page.wait_visibility_element((By.XPATH, "//div[@role='dialog']"))
    page.click(locator.DELETE_CONFIRM_BTN)


@pytest.mark.e2e
def test_sc_017_bucket_crud(logged_in_setup):
    driver = logged_in_setup
    page = ObjectPage(driver)
    timestamp = int(time.time())
    bucket_name = f"team3-bucket-{timestamp}"
    bucket_name_renamed = f"{bucket_name}-renamed"

    page.navigate_to_bucket_list()
    page.click(locator.BUCKET_CREATE_BTN)

    name_input = page.clear_and_type(locator.BUCKET_NAME_INPUT, bucket_name)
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

    name_input = page.clear_and_type(locator.BUCKET_NAME_INPUT, bucket_name_renamed)

    size_input = page.clear_and_type(locator.BUCKET_SIZE_INPUT, "20")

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

    page.wait_for_page_load()

    try:
        page.wait_item_removed_from_list(bucket_name_renamed)
    except TimeoutException:
        pytest.fail(f"버킷 삭제 실패: {bucket_name_renamed}이 목록에 여전히 존재합니다")


@pytest.mark.e2e
def test_sc_018_user_crud(logged_in_setup):
    driver = logged_in_setup
    page = ObjectPage(driver)
    timestamp = int(time.time())
    user_name = f"team3-user-{timestamp}"
    user_name_renamed = f"{user_name}-renamed"

    page.navigate_to_user_list()
    page.click(locator.USER_CREATE_BTN)

    name_input = page.clear_and_type(locator.USER_NAME_INPUT, user_name)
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

    name_input = page.clear_and_type(locator.USER_NAME_INPUT, user_name_renamed)

    page.click(locator.SAVE_BTN)
    page.wait_for_title_change(user_name_renamed)

    updated_title = page.get_detail_page_title()
    assert updated_title == user_name_renamed, (
        "⛔test_sc_021_user_crud - 사용자 이름 변경 실패: "
        f"expected={user_name_renamed}, actual={updated_title}"
    )

    page.click(locator.USER_DELETE_BTN)
    page.click(locator.MODAL_DELETE_BTN)

    page.wait_for_page_load()

    try:
        page.wait_item_removed_from_list(user_name_renamed)
    except TimeoutException:
        pytest.fail(f"사용자 삭제 실패: {user_name_renamed}이 목록에 여전히 존재합니다")


@pytest.mark.e2e
def test_sc_019_permission_crud(logged_in_setup):
    driver = logged_in_setup
    page = ObjectPage(driver)
    timestamp = int(time.time())
    bucket_name = f"team3-bucket-{timestamp}"
    user_name = f"team3-user-{timestamp}"

    page.navigate_to_bucket_list()
    page.click(locator.BUCKET_CREATE_BTN)

    name_input = page.clear_and_type(locator.BUCKET_NAME_INPUT, bucket_name)

    page.click(locator.BUCKET_SUBMIT_BTN)
    page.wait_for_title_change(bucket_name)

    detail_title = page.get_detail_page_title()
    assert detail_title == bucket_name, (
        "⛔test_sc_022_permission_crud - Setup 실패: "
        f"버킷 생성 실패 - expected={bucket_name}, actual={detail_title}"
    )

    status = page.wait_for_bucket_active(bucket_name)
    assert status == "활성화", (
        f"⛔test_sc_022_permission_crud - Setup 실패: 버킷 미활성화 - {status}"
    )

    page.navigate_to_user_list()
    page.click(locator.USER_CREATE_BTN)

    name_input = page.clear_and_type(locator.USER_NAME_INPUT, user_name)

    page.click(locator.USER_SUBMIT_BTN)

    assert page.is_item_in_list(user_name), (
        f"⛔test_sc_022_permission_crud - Setup 실패: 사용자 {user_name} 생성 실패"
    )

    page.click_item_in_list(user_name)

    status = page.wait_for_user_active(user_name)
    assert status == "활성화", (
        f"⛔test_sc_022_permission_crud - Setup 실패: 사용자 미활성화 - {status}"
    )

    page.click(locator.PERMISSION_ADD_BTN)

    page.click(locator.PERMISSION_BUCKET_DROPDOWN)
    bucket_option = locator.get_dropdown_option(bucket_name)
    page.click_with_js(bucket_option)

    page.click(locator.PERMISSION_TYPE_DROPDOWN)
    permission_option = locator.get_dropdown_option("읽기 전용")
    page.click_with_js(permission_option)

    page.click(locator.PERMISSION_SUBMIT_BTN)

    status = page.wait_for_permission_active(bucket_name, user_name)
    assert status == "활성화", (
        f"⛔test_sc_022_permission_crud - 권한 생성 실패: {bucket_name} 상태={status}"
    )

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

    page.wait_visibility_element(locator.PERMISSION_EDIT_ICON)
    page.wait_and_click_with_retry(locator.PERMISSION_EDIT_ICON)

    page.click(locator.PERMISSION_TYPE_DROPDOWN)
    permission_option = locator.get_dropdown_option("읽기/쓰기")
    page.click_with_js(permission_option)

    modal_save_btn = (
        By.XPATH,
        "//div[@role='dialog']//button[@type='submit' and normalize-space()='저장']",
    )
    page.click(modal_save_btn)

    status = page.wait_for_permission_active(bucket_name, user_name)
    assert status == "활성화", (
        f"⛔test_sc_022_permission_crud - 권한 수정 실패: {bucket_name} 상태={status}"
    )

    permission_type_element = page.wait_visibility_element(permission_type_xpath)
    assert "읽기/쓰기" in permission_type_element.text, (
        "⛔test_sc_022_permission_crud - 권한 변경 실패: "
        f"expected=읽기/쓰기, actual={permission_type_element.text}"
    )

    page.wait_and_click_with_retry(locator.PERMISSION_DELETE_ICON)
    page.click(locator.MODAL_DELETE_BTN)

    time.sleep(3)
    page.navigate_to_user_list()
    page.click_item_in_list(user_name)

    try:
        page.wait_item_removed_from_list(bucket_name)
    except TimeoutException:
        pytest.fail(f"권한 삭제 실패: {bucket_name}이 테이블에 여전히 존재합니다")

    no_permission_msg = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located(locator.USER_NO_PERMISSION_MSG)
    )
    assert no_permission_msg.is_displayed(), (
        "⛔test_sc_022_permission_crud - 권한 삭제 실패: "
        "'권한이 없습니다' 메시지가 표시되지 않습니다"
    )

    page.click(locator.USER_DELETE_BTN)
    page.click(locator.MODAL_DELETE_BTN)

    page.navigate_to_user_list()

    page.navigate_to_bucket_list()
    page.click_item_in_list(bucket_name)

    page.click(locator.DELETE_BTN)
    page.click(locator.MODAL_DELETE_BTN)

    page.navigate_to_bucket_list()