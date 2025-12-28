from selenium.webdriver.common.by import By
from .base_page import BasePage
from .locators import RouteOptionsLocators


class RouteOptionsPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = RouteOptionsLocators
    
    def is_route_options_displayed(self):
        return self.is_displayed(self.locators.TYPE_PICKER_SHOWN)
    
    def get_active_mode(self):
        try:
            return self.get_text(self.locators.ACTIVE_MODE_TAB)
        except Exception:
            return ""
    
    def get_route_price_for_different_addresses(self):
        return self._get_text_or_empty(self.locators.ROUTE_PRICE)

    def get_route_price_for_same_address(self):
        return self._get_text_or_empty(self.locators.CARSHARING_TEXT_ELEMENT)

    def get_route_time(self):
        return self._get_text_or_empty(self.locators.DURATION_ELEMENT)

    def _get_text_or_empty(self, locator):
        try:
            return self.find_element(locator).text
        except Exception:
            return ""
    
    def switch_to_optimal_mode(self):
        self.click(self.locators.ROUTE_TYPE_OPTIMAL)
    
    def switch_to_fast_mode(self):
        self.click(self.locators.ROUTE_TYPE_FAST)
    
    def switch_to_custom_mode(self):
        self.click(self.locators.ROUTE_TYPE_CUSTOM)
    
    def get_transport_types_count(self):
        try:
            types = self.find_elements(self.locators.ALL_TRANSPORT_TYPES)
            return len(types)
        except Exception:
            return 0
    
    def select_car_transport(self):
        if self.get_active_mode() != "Свой":
            self.switch_to_custom_mode()
        self.click(self.locators.TRANSPORT_CAR)
    
    def select_foot_transport(self):
        if self.get_active_mode() != "Свой":
            self.switch_to_custom_mode()
        self.click(self.locators.TRANSPORT_FOOT)
    
    def select_taxi_transport(self):
        if self.get_active_mode() != "Свой":
            self.switch_to_custom_mode()
        self.click(self.locators.TRANSPORT_TAXI)
    
    def select_bike_transport(self):
        if self.get_active_mode() != "Свой":
            self.switch_to_custom_mode()
        self.click(self.locators.TRANSPORT_BIKE)
    
    def select_scooter_transport(self):
        if self.get_active_mode() != "Свой":
            self.switch_to_custom_mode()
        self.click(self.locators.TRANSPORT_SCOOTER)
    
    def select_drive_transport(self):
        if self.get_active_mode() != "Свой":
            self.switch_to_custom_mode()
        self.click(self.locators.TRANSPORT_DRIVE)
    
    def is_taxi_button_active(self):
        return self.is_enabled(self.locators.ORDER_TAXI_BUTTON)

    def is_book_button_active(self):
        return self.is_enabled(self.locators.BOOK_BUTTON)
    
    def call_taxi(self):
        self.click(self.locators.ORDER_TAXI_BUTTON)
    
    def click_book_button(self):
        self.click(self.locators.BOOK_BUTTON)