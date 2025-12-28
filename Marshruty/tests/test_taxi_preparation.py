import pytest
import allure
from test_data.data import Address


@allure.feature("Подготовка к заказу такси")
class TestTaxiPreparation:
  
    @allure.title("TC-04: Переключение между видами маршрута")
    def test_switch_between_route_types(self, route_page):
        """Проверяем что ПРИ ПЕРЕКЛЮЧЕНИИ ВИДОВ МАРШРУТА меняется цена"""
        
        with allure.step("Проверить что по умолчанию активен 'Быстрый'"):
            assert route_page.get_active_mode() == "Быстрый"
        
        with allure.step("Запомнить стоимость для 'Быстрого'"):
            fast_price = route_page.get_route_price_for_different_addresses()
            assert fast_price, "Цена для 'Быстрого' режима не найдена"
        
        with allure.step("Переключиться на 'Оптимальный'"):
            route_page.switch_to_optimal_mode()
            assert route_page.get_active_mode() == "Оптимальный"
        
        with allure.step("Проверить что стоимость изменилась"):
            optimal_price = route_page.get_route_price_for_different_addresses()
            assert optimal_price, "Цена для 'Оптимального' режима не найдена"
            assert fast_price != optimal_price, f"Цены должны отличаться: {fast_price} != {optimal_price}"
    
    @allure.title("TC-05: Режим 'Свой' активирует типы передвижения")
    def test_custom_mode_activates_transport_types(self, route_page):
        with allure.step("Убедиться что режим 'Быстрый' активен по умолчанию"):
            assert route_page.get_active_mode() == "Быстрый"
        
        with allure.step("Переключиться на режим 'Свой'"):
            route_page.switch_to_custom_mode() 
            assert route_page.get_active_mode() == "Свой"
        
        with allure.step("Проверить что все 6 типов транспорта отображаются"):
            transport_count = route_page.get_transport_types_count()
            assert transport_count == 6
    
    @allure.title("TC-06: Кнопка 'Вызвать такси' активна в режиме 'Быстрый'")
    def test_taxi_button_active_in_fast_mode(self, route_page):
        with allure.step("Проверить что режим 'Быстрый' активен по умолчанию"):
            assert route_page.get_active_mode() == "Быстрый"
        
        with allure.step("Проверить активность кнопки 'Вызвать такси'"):
            assert route_page.is_taxi_button_active()
    
    @allure.title("TC-07: Кнопка 'Забронировать' активна для Драйва")
    def test_book_button_active_for_drive_in_custom_mode(self, route_page):
        with allure.step("Переключиться на режим 'Свой'"):
            route_page.switch_to_custom_mode()
            assert route_page.get_active_mode() == "Свой"
        
        with allure.step("Выбрать тип транспорта 'Драйв'"):
            route_page.select_drive_transport()
        
        with allure.step("Проверить активность кнопки 'Забронировать'"):
            assert route_page.is_book_button_active()