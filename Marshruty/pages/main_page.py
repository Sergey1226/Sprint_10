from .base_page import BasePage
from .locators import MainPageLocators  


class MainPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = MainPageLocators  
    def set_route(self, from_address, to_address):
        self.fill_field(self.locators.FROM_FIELD, from_address)
        self.fill_field(self.locators.TO_FIELD, to_address)
    
    def is_map_displayed(self):
        return self.is_displayed(self.locators.MAP)
    
    def are_pins_displayed(self):
        try:
            from_pin = self.find_element(self.locators.FROM_PIN)
            to_pin = self.find_element(self.locators.TO_PIN)
            return from_pin.is_displayed() and to_pin.is_displayed()
        except:
            return False
    
    def get_pins_count(self):
        from_pins = self.find_elements(self.locators.FROM_PIN)
        to_pins = self.find_elements(self.locators.TO_PIN)
        return len(from_pins) + len(to_pins)