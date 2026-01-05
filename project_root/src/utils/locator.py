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
NIC_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='네트워크 인터페이스']]")
NIC_CREATE_BTN = (By.XPATH, "//button[contains(., '네트워크 인터페이스 생성')]")
SUBNET_DROPDOWN = (By.ID, "mui-component-select-attachedSubnetId")


#블록 스토리지
STORAGE_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='블록 스토리지']]")
BLK_STORAGE_BTN = (By.CSS_SELECTOR, "div.MuiList-root div[role='button']:nth-of-type(1)")
BLK_CREATE_BTN = (By.XPATH, "//button[contains(., '블록 스토리지 생성')]")
DISK_DROPDOWN = (By.XPATH, "//div[@role='combobox' and contains(., '빈 디스크')]")
IMAGE_OPTION = (By.CSS_SELECTOR, "li[data-value='image']")


#스냅샷
SNAP_BTN = (By.XPATH, "//span[normalize-space()='스냅샷']/ancestor::li")
SNAP_CREATE_BTN = ((By.XPATH, "//button[contains(., '스냅샷 생성')]"))
SNAP_BLK =(By.CSS_SELECTOR, "input[placeholder='블록 스토리지를 선택하세요']")
SNAP_BLK_OPTION = (By.XPATH,"//li[@role='option' and contains(., 'disk-team03-e2etest')]")
EDIT_BTN = (By.XPATH, "//button[normalize-space()='수정']")
SAVE_BTN = (By.CSS_SELECTOR, "button[type='submit']")
DELETE_BTN = (By.XPATH, "//button[normalize-space()='삭제']")
CONFIRM_DELETE_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedError")