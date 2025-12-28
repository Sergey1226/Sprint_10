import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pages.main_page import MainPage
from pages.route_options_page import RouteOptionsPage
from pages.taxi_order_page import TaxiOrderPage
from pages.waiting_page import WaitingPage
from pages.completed_order_page import CompletedOrderPage
from pages.drive_order_page import DriveOrderPage
from test_data.data import Address
from pages.locators import WaitingPageLocators
from urls import BASE_URL


@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    
    driver = webdriver.Chrome(options=options)
    driver.get(BASE_URL)
    
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def main_page(driver):
    return MainPage(driver)


@pytest.fixture(scope="function")
def route_with_different_addresses(main_page):
    main_page.set_route(Address.HVAL, Address.ZUBOVSKIY)
    return main_page


@pytest.fixture(scope="function") 
def route_with_same_address(main_page):
    main_page.set_route(Address.HVAL, Address.HVAL)
    return main_page


@pytest.fixture(scope="function")
def route_page(route_with_different_addresses, driver):
    return RouteOptionsPage(driver)


@pytest.fixture(scope="function")
def route_page_same_address(route_with_same_address, driver):
    return RouteOptionsPage(driver)


@pytest.fixture(scope="function")
def taxi_order_page(route_with_different_addresses, driver):
    route_page = RouteOptionsPage(driver)
    route_page.call_taxi()
    return TaxiOrderPage(driver)


@pytest.fixture(scope="function")
def taxi_order_ready(route_with_different_addresses, driver):
    route_page = RouteOptionsPage(driver)
    if route_page.get_active_mode() != "Быстрый":
        route_page.switch_to_fast_mode()
    
    route_page.call_taxi()
    
    taxi_page = TaxiOrderPage(driver)
    taxi_page.select_worker_tariff()
    return taxi_page


@pytest.fixture(scope="function")
def waiting_for_taxi(taxi_order_ready, driver):
    taxi_page = taxi_order_ready
    
    taxi_page.toggle_laptop_table_checkbox_with_requirements()
    
    taxi_page.submit_order()
    
    return WaitingPage(driver)


@pytest.fixture(scope="function")
def completed_taxi_order(waiting_for_taxi, driver):
    waiting_page = waiting_for_taxi
    
    waiting_page.wait_for_element_to_disappear(
        WaitingPageLocators.COUNTDOWN_TIMER,
        timeout=70
    )
    
    return CompletedOrderPage(driver)

@pytest.fixture(scope="function")
def drive_order_page(route_with_different_addresses, driver):
    route_page = RouteOptionsPage(driver)
    
    route_page.switch_to_custom_mode()
    
    route_page.select_drive_transport()
    
    route_page.click_book_button()
    
    return DriveOrderPage(driver)


@pytest.fixture(scope="function")
def route_page_for_custom_mode(route_with_different_addresses, driver):
    route_page = RouteOptionsPage(driver)
    route_page.switch_to_custom_mode()
    return route_page