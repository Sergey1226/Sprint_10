from .base_page import BasePage
from .locators import CompletedOrderLocators


class CompletedOrderPage(BasePage):
    
    def is_order_confirmed(self):
        return self.is_displayed(CompletedOrderLocators.ARRIVAL_TIME_TITLE)
    
    def get_arrival_time(self):
        return self.get_text(CompletedOrderLocators.ARRIVAL_TIME_TITLE)
    
    def get_car_number(self):
        return self.get_text(CompletedOrderLocators.CAR_NUMBER)
    
    def get_driver_rating(self):
        return self.get_text(CompletedOrderLocators.DRIVER_RATING)
    
    def is_driver_photo_displayed(self):
        return self.is_displayed(CompletedOrderLocators.DRIVER_PHOTO)
    
    def click_order_cancel(self):
        self.click(CompletedOrderLocators.ORDER_CANCEL_BUTTON)
  
    def click_order_details(self):
        self.click(CompletedOrderLocators.ORDER_DETAILS_BUTTON)
    
    def get_trip_cost(self):
        return self.get_text(CompletedOrderLocators.TRIP_COST_VALUE)
    
    def wait_for_order_confirmation(self, timeout=None):
        self.wait_for_element(CompletedOrderLocators.ARRIVAL_TIME_TITLE, timeout)

    def wait_for_details_window(self, timeout=None):
        self.wait_for_element(CompletedOrderLocators.TRIP_COST_VALUE, timeout)

    def wait_for_order_window_to_close(self, timeout=None):
        self.wait_for_element_to_disappear(CompletedOrderLocators.ARRIVAL_TIME_TITLE, timeout)