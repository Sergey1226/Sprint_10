import pytest
import allure
from test_data.utils import extract_first_number


@allure.feature("Полный флоу заказа такси")
class TestTaxiFullFlow:
    
    @allure.title("TC-11A: Появление окна ожидания машины")
    def test_waiting_window_appears_after_order(self, waiting_for_taxi):
        waiting_page = waiting_for_taxi
        
        with allure.step("Проверить окно ожидания машины"):
            assert waiting_page.is_searching_displayed()
            timer_text = waiting_page.get_timer_text()
            assert timer_text
    
    @allure.title("TC-11B: Окно совершенного заказа после таймера")
    def test_completed_order_window_after_timer(self, completed_taxi_order):
        completed_page = completed_taxi_order
        
        with allure.step("Проверить окно совершенного заказа"):
            assert completed_page.is_order_confirmed()
            arrival_time = completed_page.get_arrival_time()
            car_number = completed_page.get_car_number()
            assert car_number
    
    @allure.title("TC-11C: Проверка стоимости в деталях заказа")
    def test_cost_in_order_details_matches_tariff(self, taxi_order_ready, completed_taxi_order):
        taxi_page = taxi_order_ready
        completed_page = completed_taxi_order
        
        with allure.step("Запомнить стоимость тарифа 'Рабочий'"):
            tariff_price = taxi_page.get_selected_tariff_price()
            allure.attach(f"Стоимость тарифа 'Рабочий': {tariff_price}", 
                         name="tariff_price", attachment_type=allure.attachment_type.TEXT)
        
        with allure.step("Нажать кнопку 'Детали'"):
            completed_page.click_order_details()
            completed_page.wait_for_details_window()
        
        with allure.step("Проверить что указана стоимость из шага 1"):
            trip_cost = completed_page.get_trip_cost()
            assert trip_cost
            
            tariff_price_number = extract_first_number(tariff_price)
            trip_cost_number = extract_first_number(trip_cost)
            
            assert tariff_price_number is not None
            assert trip_cost_number is not None
            assert trip_cost_number == tariff_price_number
    
    @allure.title("TC-11D: Закрытие окна при нажатии 'Отмена'")
    @pytest.mark.xfail(reason="Баг AAA-008: окно не закрывается после нажатия 'Отмена'")
    def test_order_window_closes_on_cancel(self, completed_taxi_order):
        completed_page = completed_taxi_order
        
        with allure.step("Нажать кнопку 'Отмена'"):
            completed_page.cancel_order_and_wait_close()