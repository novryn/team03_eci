from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from src.utils.e2e_helpers import wait_and_click, wait_and_input, wait_for_text


def test_snapshot_e2e():
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        # 0. 접속
        driver.get("https://YOUR-SERVICE-URL")

        ### 1. 사이드바 > 블록스토리지 클릭
        wait_and_click(driver, By.LINK_TEXT, "블록스토리지")

        ### 2. 스냅샷 탭 클릭
        wait_and_click(driver, By.LINK_TEXT, "스냅샷")

        ### 3. 스냅샷 생성 버튼 클릭
        wait_and_click(driver, By.NAME, "createSnapshot")  # 1순위: name
        # 없으면:
        # wait_and_click(driver, By.CSS_SELECTOR, "button.snapshot-create")

        ### 4. 스냅샷 정보 입력
        snapshot_name = "e2e-snapshot-test"

        wait_and_input(driver, By.NAME, "snapshotName", snapshot_name)
        wait_and_input(driver, By.NAME, "zoneId", "zone-1")
        wait_and_input(driver, By.NAME, "blockStorage", "block-001")

        ### 5. 생성 버튼 클릭
        wait_and_click(driver, By.NAME, "submit")

        ### 6. 목록에서 생성 확인
        wait_for_text(driver, snapshot_name)

        ### 7. 생성된 스냅샷 클릭
        wait_and_click(
            driver,
            By.XPATH,
            f"//td[contains(text(), '{snapshot_name}')]"
        )

        ### 8. 수정 버튼 클릭
        wait_and_click(driver, By.NAME, "edit")

        ### 9. 이름 수정 후 저장
        updated_name = "e2e-snapshot-updated"
        wait_and_input(driver, By.NAME, "snapshotName", updated_name)
        wait_and_click(driver, By.NAME, "save")

        ### 10. 수정 확인
        wait_for_text(driver, updated_name)

        ### 11. 삭제 버튼 클릭
        wait_and_click(driver, By.NAME, "delete")

        ### 12. 삭제 확인 팝업
        wait_and_click(driver, By.NAME, "confirmDelete")

        ### 13. 목록에서 삭제 확인
        WebDriverWait(driver, 10).until_not(
            EC.presence_of_element_located(
                (By.XPATH, f"//*[contains(text(), '{updated_name}')]")
            )
        )

        print("✅ E2E 스냅샷 시나리오 테스트 성공")

    finally:
        driver.quit()
