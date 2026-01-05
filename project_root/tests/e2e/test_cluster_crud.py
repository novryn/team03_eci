import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from src.pages.base_page import BasePage
from src.utils import locator


@pytest.mark.e2e
def test_sc_012_cluster_crud(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)

    test_name = "test_sc_012_cluster_crud"

    # 테스트 데이터
    suffix = int(time.time())
    cluster_name = f"team03-e2e-test-cluster-{suffix}"
    updated_cluster_name = f"{cluster_name}-2"

    availability_zone = "gov-central-01-a"
    instance_type = "G-NBTHS-1440"

    def row_tr(name: str):
        return (By.XPATH, locator.VC_ROW_BY_NAME_XPATH.format(name))

    def go_vc_list():
        """가상 클러스터 목록으로 안정적으로 이동"""
        page.click(locator.COMPUTE_BTN)
        page.click(locator.COMPUTE_DASHBOARD_BTN) 
        page.click(locator.VIRTUAL_CLUSTER_BTN)
        page.wait_visibility_element(locator.VC_CREATE_BTN)

    # 1. 목록 진입
    go_vc_list()
    assert "/eci/compute/virtual-cluster" in page.current_url(), \
        f"⛔ {test_name} - 가상 클러스터 목록 진입 실패"

    # 2. 생성
    page.click(locator.VC_CREATE_BTN)

    name_input = page.wait_visibility_element(locator.VC_NAME_INPUT)
    name_input.send_keys(Keys.CONTROL + "a")
    name_input.send_keys(Keys.BACKSPACE)
    name_input.send_keys(cluster_name)

    page.click(locator.VC_AZ_DROPDOWN)
    page.click((By.XPATH, locator.VC_AZ_OPTION_XPATH.format(availability_zone)))
    page.click((By.XPATH, locator.VC_INSTANCE_ROW_XPATH.format(instance_type)))

    page.click(locator.SUBMIT_BTN)
    page.wait_url_contains("/eci/compute/virtual-cluster/")

    # 생성 확인 (목록)
    go_vc_list()
    page.wait_visibility_element(row_tr(cluster_name))

    # 3. 수정
    page.click(row_tr(cluster_name))
    page.wait_url_contains("/eci/compute/virtual-cluster/")

    page.click(locator.VC_EDIT_BTN)

    edit_input = page.wait_visibility_element(locator.VC_NAME_INPUT)
    edit_input.send_keys(Keys.CONTROL + "a")
    edit_input.send_keys(Keys.BACKSPACE)
    edit_input.send_keys(updated_cluster_name)

    page.click(locator.VC_SAVE_BTN)

    saved_name = page.wait_visibility_element(
        locator.VC_NAME_INPUT
    ).get_attribute("value")
    assert saved_name == updated_cluster_name, \
        f"⛔ {test_name} - 클러스터 수정 실패"

    # 수정 확인 (목록)
    go_vc_list()
    page.wait_visibility_element(row_tr(updated_cluster_name))

    # 4. 삭제
    page.click(row_tr(updated_cluster_name))
    page.wait_url_contains("/eci/compute/virtual-cluster/")

    page.click(locator.VC_DELETE_BTN)
    page.wait_visibility_element(locator.VC_DELETE_MODAL)

    page.click(locator.VC_DELETE_CHECKBOX_LABEL)
    page.click(locator.VC_MODAL_DELETE_BTN)

    # 삭제 확인
    go_vc_list()
    page.wait_invisible(row_tr(updated_cluster_name))