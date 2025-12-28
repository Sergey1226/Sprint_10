from .base_page import BasePage
from .locators import DriveOrderLocators


class DriveOrderPage(BasePage):
    
    def get_drive_tariffs_count(self):
        tariffs = [
            DriveOrderLocators.EVERYDAY_TARIFF,
            DriveOrderLocators.HIKING_TARIFF,
            DriveOrderLocators.LUXURY_TARIFF
        ]
        
        count = 0
        for tariff in tariffs:
            if self.is_displayed(tariff):
                count += 1
        return count
    
    def is_add_license_displayed(self):
        return self.is_displayed(DriveOrderLocators.ADD_LICENSE_BUTTON)
    
    def is_book_button_displayed(self):
        return self.is_displayed(DriveOrderLocators.BOOK_DRIVE_BUTTON)
    
    def fill_license_form(self, first_name, last_name, birth_date, license_number):
        self.fill_field(DriveOrderLocators.FIRST_NAME_INPUT, first_name)
        self.fill_field(DriveOrderLocators.LAST_NAME_INPUT, last_name)
        self.fill_field(DriveOrderLocators.BIRTH_DATE_INPUT, birth_date)
        self.fill_field(DriveOrderLocators.LICENSE_NUMBER_INPUT, license_number)
    
    def submit_license(self):
        self.click(DriveOrderLocators.ADD_BUTTON)
    
    def is_car_booked_displayed(self):
        return self.is_displayed(DriveOrderLocators.CAR_BOOKED_TITLE)