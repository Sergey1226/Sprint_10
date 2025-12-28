import pytest
import allure
from test_data.data import Address


@allure.feature("Отрисовка маршрута")
class TestRouteDrawing:
    
    @allure.title("TC-01: На карте отображаются две точки для разных адресов")
    def test_route_points_displayed_for_different_addresses(self, route_with_different_addresses):
        page = route_with_different_addresses
        
        with allure.step("Проверить отображение точек на карте"):
            assert page.are_pins_displayed(), "Точки маршрута не отображаются на карте"
        
        with allure.step("Проверить что точек именно две"):
            pins_count = page.get_pins_count()
            assert pins_count == 2, f"Ожидалось 2 точки, найдено: {pins_count}"