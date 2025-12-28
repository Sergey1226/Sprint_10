from .base_page import BasePage
from .locators import WaitingPageLocators


class WaitingPage(BasePage):
    
    def is_searching_displayed(self):
        return self.is_displayed(WaitingPageLocators.SEARCHING_TITLE)
    
    def get_timer_text(self):
        return self.get_text(WaitingPageLocators.COUNTDOWN_TIMER)
    
    def click_cancel(self):
        self.click(WaitingPageLocators.CANCEL_BUTTON)
    
    def click_details(self):
        self.click(WaitingPageLocators.DETAILS_BUTTON)