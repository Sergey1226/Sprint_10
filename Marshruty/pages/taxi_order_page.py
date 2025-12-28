from .base_page import BasePage
from .locators import TaxiOrderLocators
import re
from selenium.webdriver.common.by import By

class TaxiOrderPage(BasePage):
    
    def get_tariffs_count(self):
        self.wait_for_element(TaxiOrderLocators.TARIFFS_CONTAINER)
        tariffs = self.find_elements(TaxiOrderLocators.ALL_TARIFF_CARDS)
        return len(tariffs)
    
    def get_active_tariff_name(self):
        active_card = self.find_element(TaxiOrderLocators.ACTIVE_TARIFF_CARD)
        title_element = active_card.find_element(*TaxiOrderLocators.TARIFF_TITLE)
        return title_element.text
    
    def select_worker_tariff(self):
        self.click(TaxiOrderLocators.WORKER_TARIFF_CARD)

    def select_sleepy_tariff(self):
        self.click(TaxiOrderLocators.SLEEPY_TARIFF_CARD)

    def select_vacation_tariff(self):
        self.click(TaxiOrderLocators.VACATION_TARIFF_CARD)

    def select_talkative_tariff(self):
        self.click(TaxiOrderLocators.TALKATIVE_TARIFF_CARD)

    def select_comfort_tariff(self):
        self.click(TaxiOrderLocators.COMFORT_TARIFF_CARD)

    def select_glossy_tariff(self):
        self.click(TaxiOrderLocators.GLOSSY_TARIFF_CARD)
    
    def hover_worker_info_icon(self):
        self.hover(TaxiOrderLocators.WORKER_INFO_ICON)

    def hover_sleepy_info_icon(self):
        self.hover(TaxiOrderLocators.SLEEPY_INFO_ICON)

    def hover_vacation_info_icon(self):
        self.hover(TaxiOrderLocators.VACATION_INFO_ICON)

    def hover_talkative_info_icon(self):
        self.hover(TaxiOrderLocators.TALKATIVE_INFO_ICON)

    def hover_comfort_info_icon(self):
        self.hover(TaxiOrderLocators.COMFORT_INFO_ICON)

    def hover_glossy_info_icon(self):
        self.hover(TaxiOrderLocators.GLOSSY_INFO_ICON)
    
    def get_worker_tooltip_text(self):
        return self._get_tooltip_text(TaxiOrderLocators.WORKER_TARIFF_DESC)

    def get_sleepy_tooltip_text(self):
        return self._get_tooltip_text(TaxiOrderLocators.SLEEPY_TARIFF_DESC)

    def get_vacation_tooltip_text(self):
        return self._get_tooltip_text(TaxiOrderLocators.VACATION_TARIFF_DESC)

    def get_talkative_tooltip_text(self):
        return self._get_tooltip_text(TaxiOrderLocators.TALKATIVE_TARIFF_DESC)

    def get_comfort_tooltip_text(self):
        return self._get_tooltip_text(TaxiOrderLocators.COMFORT_TARIFF_DESC)

    def get_glossy_tooltip_text(self):
        return self._get_tooltip_text(TaxiOrderLocators.GLOSSY_TARIFF_DESC)
    
    def is_worker_tooltip_visible(self):
        return self.is_displayed(TaxiOrderLocators.WORKER_TARIFF_DESC)
    
    def _get_tooltip_text(self, locator):
        if self.is_displayed(locator):
            return self.get_text(locator).strip()
        return ""
    
    def are_all_form_fields_displayed(self):
        fields = [
            TaxiOrderLocators.PHONE_FIELD,
            TaxiOrderLocators.PAYMENT_FIELD,
            TaxiOrderLocators.COMMENT_FIELD,
            TaxiOrderLocators.REQUIREMENTS_FIELD
        ]
        
        for field in fields:
            if not self.is_displayed(field):
                return False
        return True
    
    def is_order_button_displayed(self):
        return self.is_displayed(TaxiOrderLocators.ORDER_BUTTON)
    
    def toggle_laptop_table_checkbox(self):
        try:
            self.click(TaxiOrderLocators.LAPTOP_TABLE_CHECKBOX)
        except:
            checkbox = self.find_element(TaxiOrderLocators.LAPTOP_TABLE_CHECKBOX)
            self.execute_script("arguments[0].click();", checkbox)
    
    def is_laptop_table_checked(self):
        element = self.find_element(TaxiOrderLocators.LAPTOP_TABLE_CHECKBOX)
        return element.is_selected()

    def submit_order(self):
        self.click(TaxiOrderLocators.ORDER_BUTTON)
        
    def get_selected_tariff_price(self):
        active_card = self.find_element(TaxiOrderLocators.ACTIVE_TARIFF_CARD)
        price_element = active_card.find_element(*TaxiOrderLocators.TARIFF_PRICE)
        return price_element.text
    
    def get_tariff_price_number(self):
        price_text = self.get_selected_tariff_price()
        numbers = re.findall(r'\d+', price_text)
        return numbers[0] if numbers else None
    
    def open_requirements(self):
        self.click(TaxiOrderLocators.REQUIREMENTS_ARROW)
    
    def scroll_to_requirements(self):
        requirements = self.find_element(TaxiOrderLocators.REQUIREMENTS_FIELD)
        self.execute_script("arguments[0].scrollIntoView(true);", requirements)
        self.execute_script("window.scrollBy(0, -50);")
    
    def toggle_laptop_table_checkbox_with_requirements(self):
        try:
            self.scroll_to_requirements()
            self.open_requirements()
            
            checkbox = self.find_element(TaxiOrderLocators.LAPTOP_TABLE_CHECKBOX)
            self.execute_script("arguments[0].click();", checkbox)
            return True
        except:
            try:
                label = self.find_element(TaxiOrderLocators.LAPTOP_TABLE_LABEL)
                self.execute_script("arguments[0].click();", label)
                return True
            except:
                return False