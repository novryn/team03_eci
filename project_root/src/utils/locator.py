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


#가상머신
COMPUTE_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='컴퓨트']]")
VM_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='가상머신']]")
VM_CREATE_BTN = (By.XPATH, "//button[contains(., '가상머신 생성')]")
INSTANCE_BTN = (By.CSS_SELECTOR, 'input[value="abb0fa6a-dcdf-459d-9313-0f51e35e7632"]')
USERNAME_INPUT = (By.CSS_SELECTOR, 'input[name="username"]')
PASSWORD_INPUT = (By.CSS_SELECTOR, 'input[name="password"]')
CONFIRM_PASSWORD_INPUT = (By.CSS_SELECTOR, 'input[name="confirmPassword"]')
NETWORKING_TAB = (By.CSS_SELECTOR, 'button[role="tab"]#simple-tab-1')
SUBNET_INPUT = (By.CSS_SELECTOR, 'input[placeholder="서브넷을 선택하세요"]')
STORAGE_TAB = (By.CSS_SELECTOR, 'button[role="tab"]#simple-tab-2')
BLK_STORAGE_INPUT = (By.CSS_SELECTOR, 'input[placeholder="블록 스토리지를 선택해주세요"]')
REVIEW_CREATE_TAB = (By.CSS_SELECTOR, 'button[role="tab"]#simple-tab-3')
VM_FINAL_CREATE_BTN = (By.CSS_SELECTOR, 'button.MuiLoadingButton-root.MuiButton-containedPrimary')
VM_INFO_TITLE = (By.XPATH, "//h6[text()='가상머신 정보']")
VM_EDIT_BTN = (By.XPATH, "//button[contains(., '수정')]")
VM_NAME = (By.XPATH, "//td[text()='vm-team03-e2etest']")
VM_SAVE_BTN = (By.XPATH, "//button[@type='submit' and text()='저장']")
VM_EDIT_NAME = (By.XPATH, "//td[text()='vm-team03-e2etest-edit']")
VM_DELETE_BTN = (By.XPATH, "//button[contains(., '삭제')]")
CHECK_BOXES = (By.CSS_SELECTOR, "input.PrivateSwitchBase-input[type='checkbox']")
VM_FINAL_DELETE_BTN = (By.XPATH, "//button[text()='삭제']")