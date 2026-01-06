from selenium.webdriver.common.by import By

# 홈
HOME_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='홈']]")


# 가상 네트워크
NETWORK_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='네트워크']]")
VNET_BTN = (By.XPATH, "//div[@role='button']//span[text()='가상 네트워크']")
VNET_CREATE_BTN = (By.XPATH, "//button[contains(., '가상 네트워크 생성')]")
NAME_INPUT = (By.CSS_SELECTOR, 'input[name="name"]')
SUBMIT_BTN = (By.XPATH, "//button[@type='submit' and text()='생성']")
DETAIL_NAME = (By.XPATH, "//p[normalize-space()='이름']/following-sibling::div//p")


# 서브넷
SUBNET_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='서브넷']]")
SUBNET_CREATE_BTN = (By.XPATH, "//button[contains(., '서브넷 생성')]")
VNET_DROPDOWN = (By.ID, "mui-component-select-attachedNetworkId")
VNET_COMBO_INPUT = (By.CSS_SELECTOR, "input[role='combobox']")
VNET_DROPDOWN = (By.XPATH, "//div[contains(., '연결된 네트워크 ID')]//button[@aria-label='Open']")


# 네트워크 인터페이스
NIC_BTN = (By.XPATH, "//span[normalize-space()='네트워크 인터페이스']/ancestor::*[@role='button']")
NIC_CREATE_BTN = (By.XPATH, "//button[contains(., '네트워크 인터페이스 생성')]")
SUBNET_DROPDOWN = (By.ID, "mui-component-select-attachedSubnetId")
NT_MENU = (By.XPATH, "//span[normalize-space()='네트워크']/ancestor::*[@role='button']")
vnet_menu = (By.XPATH, "//span[normalize-space()='가상 네트워크']/ancestor::*[@role='button']")
subnet_menu = (By.XPATH, "//span[normalize-space()='서브넷']/ancestor::*[@role='button']")
SUBNET_SELECT_VALUE = (By.ID, "mui-component-select-attachedSubnetId")


# 공인 IP
PIP_BTN = (By.XPATH, "//span[contains(text(), '공인 IP')]")
PIP_DETAIL_IP = (By.XPATH, "//p[text()='IP 주소']/following-sibling::div//p")
CREATE_PIP_BTN = (By.XPATH, "//button[normalize-space()='공인 IP 생성']")
ZONE_HIDDEN_INPUT = (By.CSS_SELECTOR, "input[name='zoneId']")
SUBMIT_PIP_BTN = (By.CSS_SELECTOR, "button[type='submit']")
PIP_TABLE_ROWS = (By.CSS_SELECTOR, "tbody tr")
EDIT_BTN = (By.XPATH, "//button[normalize-space()='수정']")
EDIT_PIP_TITLE = (By.XPATH, "//h5[contains(normalize-space(), '공인 IP 편집')]")
SAVE_SUBMIT_BTN = (By.XPATH, "//button[@type='submit' and normalize-space()='저장']")
CANCEL_PIP_BTN = (By.XPATH, "//button[normalize-space()='취소']")
DELETE_BTN = (By.XPATH, "//button[normalize-space()='삭제']")
COMBOBOX = (By.CSS_SELECTOR, "div[role='combobox'] input")
CONNECTED_NICVALUE = (
    By.XPATH,
    "//p[text()='연결된 네트워크 인터페이스']/following-sibling::div//p",
)
DELETE_CONFIRM_BTN = (By.XPATH, "//div[@role='dialog']//button[normalize-space()='삭제']")
ALL_IP_ROWS = (By.XPATH, "//tbody/tr")
LAST_IP_TEXT = (By.XPATH, "//tbody/tr[last()]/td[1]")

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
DETAIL_PAGE_TITLE = (By.XPATH, "//h5[1]")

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


# 가상머신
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
VM_FINAL_CREATE_BTN = (By.CSS_SELECTOR, "button.MuiLoadingButton-root.MuiButton-containedPrimary")
VM_INFO_TITLE = (By.XPATH, "//h6[text()='가상머신 정보']")
VM_EDIT_BTN = (By.XPATH, "//button[contains(., '수정')]")
VM_NAME = (By.XPATH, "//td[text()='vm-team03-e2etest']")
VM_SAVE_BTN = (By.XPATH, "//button[@type='submit' and text()='저장']")
VM_EDIT_NAME = (By.XPATH, "//td[text()='vm-team03-e2etest-edit']")
VM_DELETE_BTN = (By.XPATH, "//button[contains(., '삭제')]")
CHECK_BOXES = (By.CSS_SELECTOR, "table input[type='checkbox']")
CHECK_BOXES_ALL = (By.CSS_SELECTOR, "div[role='dialog'] input[type='checkbox']")
VM_FINAL_DELETE_BTN = (
    By.XPATH,
    "//button[contains(@class, 'MuiButton-containedError') and text()='삭제']",
)
VM_DELETE_DONE_MSG = (By.XPATH, "//span[contains(text(), '삭제 완료')]")
DELETE_DIALOG = (By.CSS_SELECTOR, "div[role='presentation'].MuiDialog-root")

# 스냅샷
SNAP_BTN = (By.XPATH, "//span[normalize-space()='스냅샷']/ancestor::li")
SNAP_CREATE_BTN = (By.XPATH, "//button[contains(., '스냅샷 생성')]")
SNAP_BLK = (By.CSS_SELECTOR, "input[placeholder='블록 스토리지를 선택하세요']")
SNAP_BLK_OPTION = (By.XPATH, "//li[@role='option' and contains(., 'disk-team03-e2etest')]")
EDIT_BTN = (By.XPATH, "//button[normalize-space()='수정']")
SAVE_BTN = (By.CSS_SELECTOR, "button[type='submit']")
CONFIRM_DELETE_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedError")


# 스냅샷 스케줄러
SCHEDULER_BTN = (By.XPATH, "//span[normalize-space()='스냅샷 스케줄러']/ancestor::li")
SCHEDULER_CREATE_BTN = (By.XPATH, "//button[contains(., '스케줄러 생성')]")
CRON_INPUT = (By.NAME, "cronExpression")
MAX_INPUT = (By.NAME, "maxSnapshots")
EDIT_CRON = (By.XPATH, "//p[normalize-space()='Cron 표현식']/following-sibling::div//p")
EDIT_MAX = (By.XPATH, "//p[normalize-space()='최대 스냅샷 수']/following-sibling::div//p")


# 가상 클러스터
COMPUTE_BTN = (By.XPATH, "//div[@role='button'][.//span[normalize-space()='컴퓨트']]")
COMPUTE_DASHBOARD_BTN = (
    By.XPATH,
    "//div[@role='button' and .//span[normalize-space()='대시보드']]",
)
VIRTUAL_CLUSTER_BTN = (
    By.XPATH,
    "//div[@role='button' and .//span[normalize-space()='가상 클러스터']]",
)
VC_CREATE_BTN = (By.XPATH, "//button[contains(., '가상 클러스터 생성')]")
VC_ROW_BY_NAME_XPATH = "//tbody//tr[.//td[normalize-space()='{}']]"
VC_NAME_INPUT = (By.CSS_SELECTOR, "input[name='name']")
VC_AZ_DROPDOWN = (By.ID, "mui-component-select-zoneId")
VC_AZ_OPTION_XPATH = "//li[@role='option' and normalize-space()='{}']"
VC_INSTANCE_ROW_XPATH = "//tr[.//td[normalize-space()='{}']]"
SUBMIT_BTN = (
    By.XPATH,
    "//button[@type='submit' and (normalize-space()='저장' or normalize-space()='생성')]",
)
VC_SAVE_BTN = (By.XPATH, "//button[@type='submit' and normalize-space()='저장']")
VC_EDIT_BTN = (By.XPATH, "//button[normalize-space()='수정']")
VC_DELETE_BTN = (By.XPATH, "//button[normalize-space()='삭제']")
VC_DELETE_MODAL = (By.XPATH, "//div[@role='dialog']")
VC_DELETE_CHECKBOX_LABEL = (By.XPATH, "//div[@role='dialog']//label[contains(., '가상 클러스터')]")
VC_MODAL_DELETE_BTN = (By.XPATH, "//div[@role='dialog']//button[normalize-space()='삭제']")
