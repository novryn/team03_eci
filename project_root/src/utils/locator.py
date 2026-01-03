from selenium.webdriver.common.by import By


#가상 네트워크
NETWORK_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='네트워크']]")
VNET_BTN = (By.XPATH, "//div[@role='button']//span[text()='가상 네트워크']")
VNET_CREATE_BTN = (By.XPATH, "//button[contains(., '가상 네트워크 생성')]")
NAME_INPUT = (By.CSS_SELECTOR, 'input[name="name"]')
SUBMIT_BTN = (By.XPATH, "//button[@type='submit' and text()='생성']")


#서브넷
SUBNET_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='서브넷']]")
SUBNET_CREATE_BTN = (By.XPATH, "//button[contains(., '서브넷 생성')]")
VNET_DROPDOWN = (By.ID, "mui-component-select-attachedNetworkId")


#네트워크 인터페이스
NIC_BTN = (By.XPATH,"//span[normalize-space()='네트워크 인터페이스']/ancestor::*[@role='button']")
NIC_CREATE_BTN = (By.XPATH, "//button[contains(., '네트워크 인터페이스 생성')]")
SUBNET_DROPDOWN = (By.ID, "mui-component-select-attachedSubnetId")
NT_MENU = (By.XPATH,"//span[normalize-space()='네트워크']/ancestor::*[@role='button']")
vnet_menu = (By.XPATH,"//span[normalize-space()='가상 네트워크']/ancestor::*[@role='button']")
subnet_menu = (By.XPATH,"//span[normalize-space()='서브넷']/ancestor::*[@role='button']")

#공인 IP
PIP_BTN = (By.XPATH,"//span[normalize-space()='공인 IP']/ancestor::*[@role='button']")
CREATE_PIP_BTN = (By.XPATH,"//button[normalize-space()='공인 IP 생성']")
ZONE_HIDDEN_INPUT = (By.CSS_SELECTOR, "input[name='zoneId']")
SUBMIT_PIP_BTN = (By.CSS_SELECTOR,"button[type='submit']")
PIP_TABLE_ROWS = (By.CSS_SELECTOR, "tbody tr")
EDIT_PIP_BTN = (By.XPATH,"//button[normalize-space()='수정']")
DELETE_PIP_BTN = (By.XPATH,"//button[normalize-space()='삭제']")
NIC_COMBOBOX = (By.XPATH,"//legend//span[text()='연결된 네트워크 인터페이스']"
                "/ancestor::fieldset""/preceding-sibling::div""//input[@role='combobox']")
CONNECTED_NIC = (By.XPATH,"//span[text()='연결된 네트워크 인터페이스']""/following-sibling::p")
DELETE_CONFIRM_BTN = (By.XPATH,"//button[normalize-space()='삭제']")


#블록 스토리지
STORAGE_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='블록 스토리지']]")
BLK_STORAGE_BTN = (By.CSS_SELECTOR, "div.MuiList-root div[role='button']:nth-of-type(1)")
BLK_CREATE_BTN = (By.XPATH, "//button[contains(., '블록 스토리지 생성')]")
DISK_DROPDOWN = (By.XPATH, "//div[@role='combobox' and contains(., '빈 디스크')]")
IMAGE_OPTION = (By.CSS_SELECTOR, "li[data-value='image']")