import pytest
import allure
from test_data.data import ExpectedText


@allure.feature("Блок с выбором маршрута")
class TestRouteBlock:
    
    @allure.title("TC-02: Блок маршрута отображается для разных адресов")
    def test_route_block_displayed_for_different_addresses(self, route_page):
        with allure.step("Проверить отображение блока маршрута"):
            assert route_page.is_route_options_displayed()
        
        with allure.step("Проверить что цена содержит 'руб'"):
            price = route_page.get_route_price_for_different_addresses()
            assert "руб" in price, f"Цена не содержит 'руб': {price}"

    @allure.title("TC-03: Блок маршрута отображается для одинаковых адресов")
    def test_route_block_displayed_for_same_address(self, route_page_same_address):
        with allure.step("Проверить отображение блока маршрута"):
            assert route_page_same_address.is_route_options_displayed()
        
        with allure.step("Проверить текст 'Авто Бесплатно'"):
            price = route_page_same_address.get_route_price_for_same_address()
            assert price == ExpectedText.CARSHARING_TEXT, f"Ожидалось '{ExpectedText.CARSHARING_TEXT}', получено '{price}'"
        
        with allure.step("Проверить время '0 мин.'"):
            time = route_page_same_address.get_route_time()
            assert time == ExpectedText.ZERO_MINUTES, f"Ожидалось '{ExpectedText.ZERO_MINUTES}', получено '{time}'"