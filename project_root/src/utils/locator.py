from selenium.webdriver.common.by import By

NETWORK_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='네트워크']]")
VNET_BTN = (By.XPATH, "//div[@role='button']//span[text()='가상 네트워크']")
VNET_CREATE_BTN = (By.XPATH, "//button[contains(., '가상 네트워크 생성')]")
NAME_INPUT = (By.CSS_SELECTOR, 'input[name="name"]')
SUBMIT_BTN = (By.XPATH, "//button[@type='submit' and text()='생성']")

SUBNET_BTN = (By.XPATH, "//div[@role='button'][.//span[text()='서브넷']]")
SUBNET_CREATE_BTN = (By.XPATH, "//button[contains(., '서브넷 생성')]")
VNET_DROPDOWN = (By.ID, "mui-component-select-attachedNetworkId")