from selenium.webdriver.common.by import By


# 가상 네트워크
NETWORK_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='네트워크']]")
VNET_BTN = (By.XPATH, "//div[@role='button']//span[text()='가상 네트워크']")
VNET_CREATE_BTN = (By.XPATH, "//button[contains(., '가상 네트워크 생성')]")
NAME_INPUT = (By.CSS_SELECTOR, 'input[name="name"]')
SUBMIT_BTN = (By.XPATH, "//button[@type='submit' and text()='생성']")


# 서브넷
SUBNET_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='서브넷']]")
SUBNET_CREATE_BTN = (By.XPATH, "//button[contains(., '서브넷 생성')]")
VNET_DROPDOWN = (By.ID, "mui-component-select-attachedNetworkId")


# 네트워크 인터페이스
NIC_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='네트워크 인터페이스']]")
NIC_CREATE_BTN = (By.XPATH, "//button[contains(., '네트워크 인터페이스 생성')]")
SUBNET_DROPDOWN = (By.ID, "mui-component-select-attachedSubnetId")


# 블록 스토리지
STORAGE_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='블록 스토리지']]")
BLK_STORAGE_BTN = (By.CSS_SELECTOR, "div.MuiList-root div[role='button']:nth-of-type(1)")
BLK_CREATE_BTN = (By.XPATH, "//button[contains(., '블록 스토리지 생성')]")
DISK_DROPDOWN = (By.XPATH, "//div[@role='combobox' and contains(., '빈 디스크')]")
IMAGE_OPTION = (By.CSS_SELECTOR, "li[data-value='image']")


# 오브젝트 스토리지
## 공통 버튼
EDIT_BTN = (By.XPATH, "//button[@type='button' and normalize-space()='수정']")
SAVE_BTN = (By.XPATH, "//button[@type='submit' and normalize-space()='저장']")
DELETE_BTN = (By.XPATH, "//button[@type='button' and normalize-space()='삭제']")

## 메뉴
OBJECT_STORAGE_MENU = (
    By.XPATH,
    "//*[@role='button'][.//span[normalize-space()='오브젝트 스토리지']]",
)
BUCKET_MENU = (By.XPATH, "//*[@role='button'][.//span[normalize-space()='버킷']]")
USER_MENU = (By.XPATH, "//*[@role='button'][.//span[normalize-space()='사용자']]")

## 버킷
BUCKET_CREATE_BTN = (By.XPATH, "//button[normalize-space()='버킷 생성']")
BUCKET_NAME_INPUT = (By.NAME, "name")
BUCKET_SIZE_INPUT = (By.NAME, "sizeGib")
BUCKET_SUBMIT_BTN = (By.XPATH, "//button[@type='submit' and normalize-space()='버킷 생성하기']")

## 사용자
USER_CREATE_BTN = (By.XPATH, "//button[@type='button' and normalize-space()='사용자 생성']")
USER_NAME_INPUT = (By.NAME, "name")
USER_SUBMIT_BTN = (By.XPATH, "//button[@type='submit' and normalize-space()='사용자 생성']")
USER_DELETE_BTN = (By.XPATH, "//button[@type='button' and normalize-space()='사용자 삭제']")

## 권한
PERMISSION_ADD_BTN = (By.XPATH, "//button[@type='button' and normalize-space()='권한 추가']")
PERMISSION_BUCKET_DROPDOWN = (
    By.XPATH,
    "//label[normalize-space()='오브젝트 스토리지']/following::div[@role='combobox'][1]",
)
PERMISSION_TYPE_DROPDOWN = (
    By.XPATH,
    "//label[normalize-space()='권한']/following::div[@role='combobox'][1]",
)
PERMISSION_SUBMIT_BTN = (
    By.XPATH,
    "//div[@role='dialog']//button[@type='submit' and normalize-space()='생성']",
)
PERMISSION_EDIT_ICON = (By.CSS_SELECTOR, "button[aria-label='권한 수정']")
PERMISSION_DELETE_ICON = (By.CSS_SELECTOR, "button[aria-label='권한 삭제']")

USER_NO_PERMISSION_MSG = (By.XPATH, "//*[normalize-space()='권한이 없습니다.']")

## 상세 페이지 공통
DETAIL_PAGE_TITLE = (By.XPATH, "//h5[normalize-space()='기본 정보']/preceding::h5[1]")

## 모달
MODAL_DIALOG = (By.XPATH, "//div[@role='dialog']")
MODAL_DELETE_BTN = (
    By.XPATH,
    "//div[@role='dialog']//button[@type='button' and normalize-space()='삭제']",
)
MODAL_CANCEL_BTN = (By.XPATH, "//div[@role='dialog']//button[normalize-space()='취소']")


## 드롭다운 옵션 함수
def get_dropdown_option(option_text: str):
    return (
        By.XPATH,
        (f"//ul[@role='listbox']//li[@role='option' and normalize-space()='{option_text}']"),
    )
