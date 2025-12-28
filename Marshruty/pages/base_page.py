from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By


class BasePage:
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    
    def find_element(self, locator, timeout=None):
        if timeout is not None:
            wait = WebDriverWait(self.driver, timeout)
        else:
            wait = self.wait
            
        return wait.until(
            EC.presence_of_element_located(locator),
            message=f"Элемент {locator} не найден"
        )
    
    def find_elements(self, locator, timeout=None):
        if timeout is not None:
            wait = WebDriverWait(self.driver, timeout)
        else:
            wait = self.wait
            
        return wait.until(
            EC.presence_of_all_elements_located(locator),
            message=f"Элементы {locator} не найдены"
        )
    
    def wait_for_element(self, locator, timeout=None):
        if timeout is not None:
            wait = WebDriverWait(self.driver, timeout)
        else:
            wait = self.wait
            
        return wait.until(
            EC.visibility_of_element_located(locator),
            message=f"Элемент {locator} не появился"
        )
    
    def click(self, locator):
        element = self.wait_for_element(locator)
        element.click()
    
    def hover(self, locator):
        element = self.wait_for_element(locator)
        ActionChains(self.driver).move_to_element(element).perform()
    
    def get_text(self, locator):
        return self.wait_for_element(locator).text
    
    def is_displayed(self, locator, timeout=None):
        try:
            if timeout is not None:
                wait = WebDriverWait(self.driver, timeout)
            else:
                wait = self.wait
                
            element = wait.until(EC.visibility_of_element_located(locator))
            return element.is_displayed()
        except:
            return False
    
    def is_element_present(self, locator, timeout=None):
        try:
            if timeout is not None:
                wait = WebDriverWait(self.driver, timeout)
            else:
                wait = self.wait
                
            wait.until(EC.presence_of_element_located(locator))
            return True
        except:
            return False
    
    def is_enabled(self, locator, timeout=None):
        try:
            element = self.find_element(locator, timeout)
            return element.is_enabled()
        except:
            return False
    
    def wait_for_element_to_disappear(self, locator, timeout=None):
        if timeout is not None:
            wait = WebDriverWait(self.driver, timeout)
        else:
            wait = self.wait
            
        return wait.until(
            EC.invisibility_of_element_located(locator),
            message=f"Элемент {locator} не исчез"
        )
    
    def fill_field(self, locator, text):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)
    
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)
    
    def take_screenshot(self, filename):
        return self.driver.save_screenshot(filename)