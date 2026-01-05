import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from src.pages.base_page import BasePage
from src.utils import locator


@pytest.mark.e2e
def test_sc_012_cluster_crud(logged_in_setup):
    driver = logged_in_setup
    page = BasePage(driver)

    # 테스트 데이터
    cluster_name = "team03-e2e-test-cluster"
    updated_cluster_name = "team03-e2e-test-cluster-2"
    availability_zone = "gov-central-01-a"
    instance_type = "G-NBTHS-1440"

    def row_cell(name: str):
        return (By.XPATH, locator.VC_ROW_NAME_XPATH.format(name))

    #컴퓨트 > 가상 클러스터 진입
    page.click(locator.COMPUTE_BTN)
    page.click(locator.VIRTUAL_CLUSTER_BTN)
    page.wait_url_contains("/eci/compute/virtual-cluster")
    assert "/eci/compute/virtual-cluster" in page.current_url(), \
    "⛔ test_sc_012_cluster_crud - 가상클러스터 목록 진입 실패"

    #생성 버튼 클릭
    page.click(locator.VC_CREATE_BTN)

    #가상 클러스터 기본 정보 입력
    name_input = page.wait_visibility_element(locator.VC_NAME_INPUT)
    name_input.send_keys(Keys.CONTROL + "a")
    name_input.send_keys(Keys.BACKSPACE)
    name_input.send_keys(cluster_name)

    page.click(locator.VC_AZ_DROPDOWN)
    page.click((By.XPATH, locator.VC_AZ_OPTION_XPATH.format(availability_zone)))
    page.click((By.XPATH, locator.VC_INSTANCE_ROW_XPATH.format(instance_type)))

    #생성
    page.click(locator.SUBMIT_BTN)
    page.wait_url_contains("/eci/compute/virtual-cluster/")

    # ✅ 생성 확인은 목록 row 노출로 확인 (URL 직접 진입)
    # driver.get("https://qatrack.elice.io/eci/compute/virtual-cluster")
    # page.wait_url_contains("/eci/compute/virtual-cluster")

    # page.wait_visibility_element(row_cell(cluster_name))

    # 생성된 클러스터 상세로 진입
    # page.click(row_cell(cluster_name))

    #수정
    page.click(locator.VC_EDIT_BTN)

    edit_input = page.wait_visibility_element(locator.VC_NAME_INPUT)
    edit_input.send_keys(Keys.CONTROL + "a")
    edit_input.send_keys(Keys.BACKSPACE)
    edit_input.send_keys(updated_cluster_name)

    page.click(locator.VC_SAVE_BTN)

    #수정 확인
    saved_name = page.wait_visibility_element(locator.VC_NAME_INPUT).get_attribute("value")
    assert saved_name == updated_cluster_name, (
        f"⛔ test_sc_012_cluster_crud - 클러스터 이름 수정 실패 (value={saved_name})"
    )

    #삭제
    driver.get("https://qatrack.elice.io/eci/compute/virtual-cluster")
    page.wait_url_contains("/eci/compute/virtual-cluster")

    page.wait_visibility_element(row_cell(updated_cluster_name))
    page.click(row_cell(updated_cluster_name))

    page.click(locator.VC_DELETE_BTN)

    page.wait_visibility_element(locator.VC_DELETE_MODAL)

    #삭제 모달 체크박스 클릭
    page.click(locator.VC_DELETE_CHECKBOX_LABEL)

    page.click(locator.VC_MODAL_DELETE_BTN)

    #삭제 확인
    driver.get("https://qatrack.elice.io/eci/compute/virtual-cluster")
    page.wait_invisible(row_cell(updated_cluster_name))