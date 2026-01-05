from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC    





class PublicIpListPage(BasePage):
    IP_CELLS = (By.CSS_SELECTOR, "tbody tr td:first-child")

    def get_all_public_ips(self) -> set[str]:
        cells = self.find_elements(self.IP_CELLS)
        return {cell.text.strip() for cell in cells if cell.text.strip()}


    def open_detail_by_ip(self, ip: str):
        ip_link = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    f"//tbody//td[normalize-space()='{ip}']"
                )
            )
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            ip_link
        )
        ip_link.click()