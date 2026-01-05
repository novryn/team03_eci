from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC    

locators = {
    "network_menu" : 
    (By.XPATH,"//span[normalize-space()='네트워크']/ancestor::*[@role='button']"),
    "vnet_menu" : 
    (By.XPATH,"//span[normalize-space()='가상 네트워크']/ancestor::*[@role='button']"),
    "subnet_menu" : 
    (By.XPATH,"//span[normalize-space()='서브넷']/ancestor::*[@role='button']"),
    "nic_menu" :
    (By.XPATH,"//span[normalize-space()='네트워크 인터페이스']/ancestor::*[@role='button']"),
    "pip_menu" :
    (By.XPATH,"//span[normalize-space()='퍼블릭 IP']/ancestor::*[@role='button']"),
    "create_pip_button" : (By.CSS_SELECTOR,"button[type='button']"),
    "submit_pip_button": (By.CSS_SELECTOR,"button[type='submit']"),
    "edit_pip_button": (By.XPATH,"//button[normalize-space()='수정']"),
    "delete_pip_button": (By.XPATH,"//button[normalize-space()='삭제']"),
    "nic_autocomplete_input": (By.CSS_SELECTOR,"input[role='combobox']"),
}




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