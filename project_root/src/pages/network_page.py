from selenium.webdriver.common.by import By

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

}