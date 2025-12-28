import pytest
import allure
from pages.route_options_page import RouteOptionsPage
from pages.taxi_order_page import TaxiOrderPage
from test_data.data import Address, TariffDescriptions, ExpectedText


@allure.feature("Заказ тарифа Такси")
class TestTaxiOrder:
    
    @allure.title("TC-08: Форма заказа содержит 6 тарифов")
    def test_taxi_order_form_with_all_tariffs(self, taxi_order_page):
        
        with allure.step("Проверить количество тарифов"):
            tariffs_count = taxi_order_page.get_tariffs_count()
            assert tariffs_count == 6
        
        with allure.step("Проверить наличие активного тарифа"):
            active_tariff_name = taxi_order_page.get_active_tariff_name()
            assert active_tariff_name
            allure.attach(f"Активный тариф: {active_tariff_name}", 
                         name="active_tariff", attachment_type=allure.attachment_type.TEXT)
    
    @allure.title("TC-09: Описание появляется при наведении на иконку i")
    @pytest.mark.xfail(reason="Баг AAA-001: тултип с описанием не появляется при наведении, только после выбора тарифа")
    def test_tariff_tooltip_appears_on_hover(self, taxi_order_page):
        
        with allure.step("Навести курсор на иконку 'i' тарифа 'Рабочий' без выбора тарифа"):
            taxi_order_page.hover_worker_info_icon()
        
        with allure.step("Проверить, что тултип с описанием отображается"):
            is_visible = taxi_order_page.is_worker_tooltip_visible()
            assert is_visible, "Тултип с описанием не появился при наведении на иконку i"
    
    @allure.title("TC-09: Описание тарифа 'Рабочий' соответствует ТЗ")
    @pytest.mark.xfail(reason="Баг AAA-002: описание не соответствует ТЗ")
    def test_worker_tariff_description_matches_tz(self, taxi_order_page):
        taxi_order_page.select_worker_tariff()
        taxi_order_page.hover_worker_info_icon()
        description = taxi_order_page.get_worker_tooltip_text()
        
        assert description == TariffDescriptions.WORKER, (
            f"Описание тарифа 'Рабочий' не соответствует ТЗ\n"
            f"Ожидалось: '{TariffDescriptions.WORKER}'\n"
            f"Получено: '{description}'"
        )
    
    @allure.title("TC-09: Описание тарифа 'Сонный' соответствует ТЗ")
    @pytest.mark.xfail(reason="Баг AAA-003: описание не соответствует ТЗ")
    def test_sleepy_tariff_description_matches_tz(self, taxi_order_page):
        taxi_order_page.select_sleepy_tariff()
        taxi_order_page.hover_sleepy_info_icon()
        description = taxi_order_page.get_sleepy_tooltip_text()
        
        assert description == TariffDescriptions.SLEEPY
    
    @allure.title("TC-09: Описание тарифа 'Отпускной' соответствует ТЗ")
    @pytest.mark.xfail(reason="Баг AAA-004: описание не соответствует ТЗ")
    def test_vacation_tariff_description_matches_tz(self, taxi_order_page):
        taxi_order_page.select_vacation_tariff()
        taxi_order_page.hover_vacation_info_icon()
        description = taxi_order_page.get_vacation_tooltip_text()
        
        assert description == TariffDescriptions.VACATION
    
    @allure.title("TC-09: Описание тарифа 'Разговорчивый' соответствует ТЗ")
    @pytest.mark.xfail(reason="Баг AAA-005: описание не соответствует ТЗ")
    def test_talkative_tariff_description_matches_tz(self, taxi_order_page):
        taxi_order_page.select_talkative_tariff()
        taxi_order_page.hover_talkative_info_icon()
        description = taxi_order_page.get_talkative_tooltip_text()
        
        assert description == TariffDescriptions.TALKATIVE
    
    @allure.title("TC-09: Описание тарифа 'Утешительный' соответствует ТЗ")
    @pytest.mark.xfail(reason="Баг AAA-006: описание не соответствует ТЗ")
    def test_comfort_tariff_description_matches_tz(self, taxi_order_page):
        taxi_order_page.select_comfort_tariff()
        taxi_order_page.hover_comfort_info_icon()
        description = taxi_order_page.get_comfort_tooltip_text()
        
        assert description == TariffDescriptions.COMFORT
    
    @allure.title("TC-09: Описание тарифа 'Глянцевый' соответствует ТЗ")
    @pytest.mark.xfail(reason="Баг AAA-007: описание не соответствует ТЗ")
    def test_glossy_tariff_description_matches_tz(self, taxi_order_page):
        taxi_order_page.select_glossy_tariff()
        taxi_order_page.hover_glossy_info_icon()
        description = taxi_order_page.get_glossy_tooltip_text()
        
        assert description == TariffDescriptions.GLOSSY
    
    @allure.title("TC-10: Форма заказа содержит все обязательные поля")
    def test_order_form_contains_all_required_fields(self, taxi_order_page):
        with allure.step("Проверить наличие всех полей формы"):
            assert taxi_order_page.are_all_form_fields_displayed()
    
    @allure.title("TC-10: Кнопка заказа отображается на форме")
    def test_order_button_is_displayed(self, taxi_order_page):
        with allure.step("Проверить отображение кнопки заказа"):
            assert taxi_order_page.is_order_button_displayed()