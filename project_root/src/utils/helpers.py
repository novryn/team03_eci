from selenium.webdriver.support.ui import WebDriverWait

def wait_for(driver, condition, timeout=10):
    return WebDriverWait(driver, timeout).until(condition)