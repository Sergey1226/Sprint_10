# from selenium.webdriver.common.by import By


# class MainPageLocators:
#     """Локаторы ТОЛЬКО для главной страницы (поля ввода, карта)"""
    
#     # Поля ввода адресов
#     FROM_FIELD = (By.XPATH, "//input[@id='from']")
#     TO_FIELD = (By.XPATH, "//input[@id='to']")
    
#     # Карта и точки на карте
#     MAP = (By.XPATH, "//div[@id='map']")
#     FROM_PIN = (By.XPATH, "(//ymaps[contains(@class, 'route-pin__label-a')])[1]")
#     TO_PIN = (By.XPATH, "(//ymaps[contains(@class, 'route-pin__label-a')])[2]")
    
#     # Блок с выбором маршрута (появляется после ввода адресов)
#     ROUTE_OPTIONS_BLOCK = (By.XPATH, "//div[@class='type-picker shown']")


# class RouteOptionsLocators:
#     """Локаторы ТОЛЬКО для блока выбора маршрута"""
    
#     # Типы маршрутов (табы)
#     ROUTE_TYPE_OPTIMAL = (By.XPATH, "//div[@class='mode' and text()='Оптимальный']")
#     ROUTE_TYPE_FAST = (By.XPATH, "//div[@class='mode' and text()='Быстрый']")
#     ROUTE_TYPE_CUSTOM = (By.XPATH, "//div[@class='mode' and text()='Свой']")
    
#     # Активный таб маршрута
#     ACTIVE_MODE_TAB = (By.XPATH, "//div[@class='mode active']")
    
#     # Типы передвижения (для режима "Свой")
#     TRANSPORT_CAR = (By.XPATH, "//div[@class='type']")  # Первый элемент
#     TRANSPORT_FOOT = (By.XPATH, "//div[@class='type']")  # Второй элемент
#     TRANSPORT_TAXI = (By.XPATH, "//div[@class='type active']")  # Третий, активный
#     TRANSPORT_BIKE = (By.XPATH, "//div[@class='type']")  # Четвертый
#     TRANSPORT_SCOOTER = (By.XPATH, "//div[@class='type']")  # Пятый
#     TRANSPORT_DRIVE = (By.XPATH, "//div[@class='type drive']")  # Шестой, с классом drive
#     TRANSPORT_TYPES_IN_CONTAINER = (By.XPATH, "//div[@class='types-container']/div")
#     # Активный тип транспорта
#     ALL_TRANSPORT_TYPES = (By.XPATH, "//div[@class='type' or @class='type active' or @class='type drive']")
    
#     # Кнопки действий
#     ORDER_TAXI_BUTTON = (By.XPATH, "//button[text()='Вызвать такси']")
#     BOOK_BUTTON = (By.XPATH, "//button[text()='Забронировать']")
    
#     # Кнопки в активном состоянии
#     CALL_TAXI_BUTTON_ACTIVE = (By.XPATH, "//button[@class='button round' and text()='Вызвать такси' and not(@disabled)]")
#     BOOK_BUTTON_ACTIVE = (By.XPATH, "//button[text()='Забронировать' and not(@disabled)]")
    
#     # Информация о маршруте
#     ROUTE_PRICE = (By.XPATH, "//div[@class='text' and contains(text(), 'руб')]")
#     ROUTE_TIME = (By.XPATH, "//div[@class='duration' and contains(text(), 'мин')]")
#     CARSHARING_RESULT = (By.XPATH, "//div[@class='text' and text()='Авто Бесплатно']")
#     CARSHARING_DURATION = (By.XPATH, "//div[@class='duration']")  # Проверять текст внутри
#     CARSHARING_TEXT_ELEMENT = (By.XPATH, "//div[@class='text']")
#     DURATION_ELEMENT = (By.XPATH, "//div[@class='duration']")
#     TYPE_PICKER_SHOWN = (By.XPATH, "//div[@class='type-picker shown']")

# class TaxiOrderLocators:
#     """Локаторы ТОЛЬКО для формы заказа такси"""
    
#     # КОНТЕЙНЕР с тарифами
#     TARIFFS_CONTAINER = (By.XPATH, "//div[@class='tariff-cards']")
#     # Заголовок тарифа (общий селектор)
#     TARIFF_TITLE = (By.XPATH, ".//div[@class='tcard-title']")
#     # Все карточки тарифов
#     ALL_TARIFF_CARDS = (By.XPATH, "//div[@class='tariff-cards']/div[contains(@class, 'tcard')]")
#     TARIFF_TITLE = (By.XPATH, ".//div[@class='tcard-title']")
#     # Названия тарифов
#     WORKER_TARIFF = (By.XPATH, ".//div[@class='tcard-title' and text()='Рабочий']")
#     SLEEPY_TARIFF = (By.XPATH, ".//div[@class='tcard-title' and text()='Сонный']")
#     VACATION_TARIFF = (By.XPATH, ".//div[@class='tcard-title' and text()='Отпускной']")
#     TALKATIVE_TARIFF = (By.XPATH, ".//div[@class='tcard-title' and text()='Разговорчивый']")
#     COMFORT_TARIFF = (By.XPATH, ".//div[@class='tcard-title' and text()='Утешительный']")
#     GLOSSY_TARIFF = (By.XPATH, ".//div[@class='tcard-title' and text()='Глянцевый']")
#     WORKER_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Рабочий']]")
#     SLEEPY_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Сонный']]")
#     VACATION_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Отпускной']]")
#     TALKATIVE_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Разговорчивый']]")
#     COMFORT_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Утешительный']]")
#     GLOSSY_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Глянцевый']]")
#     # Кнопки тарифов (иконки "i" для тултипов)
#     WORKER_INFO_ICON = (By.XPATH, "//div[@class='tcard'][.//div[text()='Рабочий']]//button[@data-for='tariff-card-0']")
#     SLEEPY_INFO_ICON = (By.XPATH, "//div[@class='tcard'][.//div[text()='Сонный']]//button[@data-for='tariff-card-1']")
#     VACATION_INFO_ICON = (By.XPATH, "//div[@class='tcard'][.//div[text()='Отпускной']]//button[@data-for='tariff-card-2']")
#     TALKATIVE_INFO_ICON = (By.XPATH, "//div[@class='tcard'][.//div[text()='Разговорчивый']]//button[@data-for='tariff-card-3']")
#     COMFORT_INFO_ICON = (By.XPATH, "//div[@class='tcard'][.//div[text()='Утешительный']]//button[@data-for='tariff-card-4']")
#     GLOSSY_INFO_ICON = (By.XPATH, "//div[@class='tcard'][.//div[text()='Глянцевый']]//button[@data-for='tariff-card-5']")
    
#     # Описания тарифов (всплывающие окна)
#     WORKER_TARIFF_DESC = (By.XPATH, "//div[@id='tariff-card-0']//div[@class='i-dPrefix']")
#     SLEEPY_TARIFF_DESC = (By.XPATH, "//div[@id='tariff-card-1']//div[@class='i-dPrefix']")
#     VACATION_TARIFF_DESC = (By.XPATH, "//div[@id='tariff-card-2']//div[@class='i-dPrefix']")
#     TALKATIVE_TARIFF_DESC = (By.XPATH, "//div[@id='tariff-card-3']//div[@class='i-dPrefix']")
#     COMFORT_TARIFF_DESC = (By.XPATH, "//div[@id='tariff-card-4']//div[@class='i-dPrefix']")
#     GLOSSY_TARIFF_DESC = (By.XPATH, "//div[@id='tariff-card-5']//div[@class='i-dPrefix']")
    
#     # Активный тариф
#     ACTIVE_TARIFF_CARD = (By.XPATH, "//div[@class='tcard active']")
    
#     # Поля формы
#     PHONE_FIELD = (By.XPATH, "//div[@class='np-text' and text()='Телефон']")
#     PAYMENT_FIELD = (By.XPATH, "//div[@class='pp-text' and text()='Способ оплаты']")
#     COMMENT_FIELD = (By.XPATH, "//label[contains(text(), 'Комментарий водителю')]")
#     REQUIREMENTS_FIELD = (By.XPATH, "//div[@class='reqs-head' and text()='Требования к заказу']")
    
#     # Чекбокс "Столик для ноутбука"
#     LAPTOP_TABLE_CHECKBOX = (By.XPATH, "//input[@type='checkbox' and following-sibling::label[contains(text(), 'Столик для ноутбука')]]")
#     LAPTOP_TABLE_LABEL = (By.XPATH, "//label[contains(text(), 'Столик для ноутбука')]")
    
#     # Кнопка заказа
#     ORDER_BUTTON = (By.XPATH, "//button[contains(@class, 'smart-button')]//span[text()='Ввести номер и заказать']")
#     ORDER_BUTTON_ENABLED = (By.XPATH, "//button[contains(@class, 'smart-button') and not(@disabled)]")

#     TARIFF_PRICE = (By.XPATH, ".//div[@class='tcard-price']")
    
#     REQUIREMENTS_ARROW = (By.XPATH, "//div[@class='reqs-arrow']")
#     REQUIREMENTS_FIELD = (By.XPATH, "//div[@class='reqs-head' and text()='Требования к заказу']")
#     # Или более точный локатор:
#     # REQUIREMENTS_ARROW = (By.XPATH, "//div[@class='reqs-header']//div[@class='reqs-arrow']")
    
#     # Чекбокс "Столик для ноутбука"
#     LAPTOP_TABLE_CHECKBOX = (By.XPATH, "//input[@type='checkbox' and following-sibling::label[contains(text(), 'Столик для ноутбука')]]")
#     LAPTOP_TABLE_LABEL = (By.XPATH, "//label[contains(text(), 'Столик для ноутбука')]")
#     SECOND_CHECKBOX_ON_PAGE = (By.XPATH, "(//input[@type='checkbox'])[2]")
#         # Карточки тарифов по названиям
#     WORKER_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Рабочий']]")
#     SLEEPY_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Сонный']]")
#     VACATION_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Отпускной']]")
#     TALKATIVE_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Разговорчивый']]")
#     COMFORT_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Утешительный']]")
#     GLOSSY_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Глянцевый']]")
# class WaitingPageLocators:
#     """Локаторы ТОЛЬКО для окна ожидания машины"""
    
#     SEARCHING_TITLE = (By.XPATH, "//*[text()='Поиск машины']")
#     COUNTDOWN_TIMER = (By.XPATH, "//div[@class='order-header-time']")
#     CANCEL_BUTTON = (By.XPATH, "//div[text()='Отменить']/preceding-sibling::button[@class='order-button']")
#     DETAILS_BUTTON = (By.XPATH, "//div[text()='Детали']/preceding-sibling::button[@class='order-button']")


# class CompletedOrderLocators:
#     """Локаторы ТОЛЬКО для окна совершенного заказа"""
    
#     ARRIVAL_TIME_TITLE = (By.XPATH, "//div[@class='order-header-title']")
#     CAR_NUMBER = (By.XPATH, "//div[@class='order-number']")
#     DRIVER_RATING = (By.XPATH, "//div[@class='order-btn-rating' and text()='4,9']")
#     DRIVER_PHOTO = (By.XPATH, "//img[@src='/static/media/bender.e90e5089.svg']")
    
#     # Кнопки в окне заказа
#     ORDER_CANCEL_BUTTON = (By.XPATH, "//div[text()='Отменить']/..")
#     ORDER_DETAILS_BUTTON = (By.XPATH, "//div[text()='Детали']/..")
    
#     # Окно деталей
#     PICKUP_ADDRESS_LABEL = (By.XPATH, "//div[@class='o-d-sh' and text()='Адрес подачи']")
#     PICKUP_ADDRESS_VALUE = (By.XPATH, "//div[@class='o-d-h' and text()='Хамовнический вал, 34']")
#     DESTINATION_ADDRESS_LABEL = (By.XPATH, "//div[@class='o-d-sh' and text()='Адрес назначения']")
#     DESTINATION_ADDRESS_VALUE = (By.XPATH, "//div[@class='o-d-h' and text()='Зубовский бульвар, 37']")
#     PAYMENT_METHOD_LABEL = (By.XPATH, "//div[@class='o-d-sh' and text()='Способ оплаты']")
#     PAYMENT_METHOD_VALUE = (By.XPATH, "//div[@class='o-d-h' and text()='Наличные']")
#     TRIP_COST_TITLE = (By.XPATH, "//div[@class='o-d-h' and text()='Еще про поездку']")
#     TRIP_COST_VALUE = (By.XPATH, "//div[@class='o-d-sh' and contains(text(), 'Стоимость')]")


# class DriveOrderLocators:
#     """Локаторы ТОЛЬКО для заказа Драйва"""
    
#     # Тарифы Драйв
#     EVERYDAY_TARIFF = (By.XPATH, "//div[@class='tcard-title' and text()='Повседневный']")
#     HIKING_TARIFF = (By.XPATH, "//div[@class='tcard-title' and text()='Походный']")
#     LUXURY_TARIFF = (By.XPATH, "//div[@class='tcard-title' and text()='Роскошный']")
    
#     # Кнопки
#     ADD_LICENSE_BUTTON = (By.XPATH, "//div[@class='np-text' and text()='Добавить права']")
#     BOOK_DRIVE_BUTTON = (By.XPATH, "//span[@class='smart-button-main' and text()='Ввести права и забронировать']")
    
#     # Окно добавления прав
#     FIRST_NAME_INPUT = (By.XPATH, "//input[@id='firstName']")
#     LAST_NAME_INPUT = (By.XPATH, "//input[@id='lastName']")
#     BIRTH_DATE_INPUT = (By.XPATH, "//input[@id='birthDate']")
#     LICENSE_NUMBER_INPUT = (By.XPATH, "(//div[@class='card-number-input']//input[@id='number'])[1]")
#     ADD_BUTTON = (By.XPATH, "//button[text()='Добавить']")
    
#     # Окно подтверждения Драйва
#     CAR_BOOKED_TITLE = (By.XPATH, "//div[text()='Машина забронирована']")
#     FREE_WAITING_TITLE = (By.XPATH, "//div[@class='order-header-title' and text()='Бесплатное ожидание']")
    
#     REQUIREMENTS_ARROW = (By.XPATH, "//div[@class='reqs-arrow']")
from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы ТОЛЬКО для главной страницы (поля ввода, карта)"""
    
    # Поля ввода адресов
    FROM_FIELD = (By.XPATH, "//input[@id='from']")
    TO_FIELD = (By.XPATH, "//input[@id='to']")
    
    # Карта и точки на карте
    MAP = (By.XPATH, "//div[@id='map']")
    FROM_PIN = (By.XPATH, "(//ymaps[contains(@class, 'route-pin__label-a')])[1]")
    TO_PIN = (By.XPATH, "(//ymaps[contains(@class, 'route-pin__label-a')])[2]")


class RouteOptionsLocators:
    """Локаторы ТОЛЬКО для блока выбора маршрута"""
    
    # Типы маршрутов (табы)
    ROUTE_TYPE_OPTIMAL = (By.XPATH, "//div[@class='mode' and text()='Оптимальный']")
    ROUTE_TYPE_FAST = (By.XPATH, "//div[@class='mode' and text()='Быстрый']")
    ROUTE_TYPE_CUSTOM = (By.XPATH, "//div[@class='mode' and text()='Свой']")
    
    # Активный таб маршрута
    ACTIVE_MODE_TAB = (By.XPATH, "//div[@class='mode active']")
    
    # Типы передвижения (для режима "Свой")
    TRANSPORT_DRIVE = (By.XPATH, "//div[@class='type drive']")
    TRANSPORT_TYPES_IN_CONTAINER = (By.XPATH, "//div[@class='types-container']/div")
    ALL_TRANSPORT_TYPES = (By.XPATH, "//div[@class='types-container']/div[contains(@class, 'type')]")
    
    # Кнопки действий
    ORDER_TAXI_BUTTON = (By.XPATH, "//button[text()='Вызвать такси']")
    BOOK_BUTTON = (By.XPATH, "//button[text()='Забронировать']")
    
    # Информация о маршруте
    ROUTE_PRICE = (By.XPATH, "//div[@class='text' and contains(text(), 'руб')]")
    ROUTE_TIME = (By.XPATH, "//div[@class='duration' and contains(text(), 'мин')]")
    CARSHARING_TEXT_ELEMENT = (By.XPATH, "//div[@class='text' and text()='Авто Бесплатно']")
    DURATION_ELEMENT = (By.XPATH, "//div[@class='duration' and text()='В пути 0 мин.']")
    TYPE_PICKER_SHOWN = (By.XPATH, "//div[@class='type-picker shown']")


class TaxiOrderLocators:
    """Локаторы ТОЛЬКО для формы заказа такси"""
    
    # КОНТЕЙНЕР с тарифами
    TARIFFS_CONTAINER = (By.XPATH, "//div[@class='tariff-cards']")
    
    # Все карточки тарифов
    ALL_TARIFF_CARDS = (By.XPATH, "//div[@class='tariff-cards']/div[contains(@class, 'tcard')]")
    
    # Заголовок тарифа (используется с .find_element внутри карточки)
    TARIFF_TITLE = (By.XPATH, ".//div[@class='tcard-title']")
    
    # Карточки тарифов
    WORKER_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Рабочий']]")
    SLEEPY_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Сонный']]")
    VACATION_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Отпускной']]")
    TALKATIVE_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Разговорчивый']]")
    COMFORT_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Утешительный']]")
    GLOSSY_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard')][.//div[text()='Глянцевый']]")
    
    # Кнопки тарифов (иконки "i" для тултипов)
    WORKER_INFO_ICON = (By.XPATH, "//div[@class='tcard'][.//div[text()='Рабочий']]//button[@data-for='tariff-card-0']")
    SLEEPY_INFO_ICON = (By.XPATH, "//div[@class='tcard'][.//div[text()='Сонный']]//button[@data-for='tariff-card-1']")
    VACATION_INFO_ICON = (By.XPATH, "//div[@class='tcard'][.//div[text()='Отпускной']]//button[@data-for='tariff-card-2']")
    TALKATIVE_INFO_ICON = (By.XPATH, "//div[@class='tcard'][.//div[text()='Разговорчивый']]//button[@data-for='tariff-card-3']")
    COMFORT_INFO_ICON = (By.XPATH, "//div[@class='tcard'][.//div[text()='Утешительный']]//button[@data-for='tariff-card-4']")
    GLOSSY_INFO_ICON = (By.XPATH, "//div[@class='tcard'][.//div[text()='Глянцевый']]//button[@data-for='tariff-card-5']")
    
    # Описания тарифов (всплывающие окна)
    WORKER_TARIFF_DESC = (By.XPATH, "//div[@id='tariff-card-0']//div[@class='i-dPrefix']")
    SLEEPY_TARIFF_DESC = (By.XPATH, "//div[@id='tariff-card-1']//div[@class='i-dPrefix']")
    VACATION_TARIFF_DESC = (By.XPATH, "//div[@id='tariff-card-2']//div[@class='i-dPrefix']")
    TALKATIVE_TARIFF_DESC = (By.XPATH, "//div[@id='tariff-card-3']//div[@class='i-dPrefix']")
    COMFORT_TARIFF_DESC = (By.XPATH, "//div[@id='tariff-card-4']//div[@class='i-dPrefix']")
    GLOSSY_TARIFF_DESC = (By.XPATH, "//div[@id='tariff-card-5']//div[@class='i-dPrefix']")
    
    # Активный тариф
    ACTIVE_TARIFF_CARD = (By.XPATH, "//div[@class='tcard active']")
    
    # Поля формы
    PHONE_FIELD = (By.XPATH, "//div[@class='np-text' and text()='Телефон']")
    PAYMENT_FIELD = (By.XPATH, "//div[@class='pp-text' and text()='Способ оплаты']")
    COMMENT_FIELD = (By.XPATH, "//label[contains(text(), 'Комментарий водителю')]")
    REQUIREMENTS_FIELD = (By.XPATH, "//div[@class='reqs-head' and text()='Требования к заказу']")
    
    # Чекбокс "Столик для ноутбука"
    LAPTOP_TABLE_CHECKBOX = (By.XPATH, "//input[@type='checkbox' and following-sibling::label[contains(text(), 'Столик для ноутбука')]]")
    LAPTOP_TABLE_LABEL = (By.XPATH, "//label[contains(text(), 'Столик для ноутбука')]")
    
    # Кнопка заказа
    ORDER_BUTTON = (By.XPATH, "//button[contains(@class, 'smart-button')]//span[text()='Ввести номер и заказать']")
    
    # Цена тарифа (используется с .find_element внутри карточки)
    TARIFF_PRICE = (By.XPATH, ".//div[@class='tcard-price']")
    
    # Стрелка для открытия требований
    REQUIREMENTS_ARROW = (By.XPATH, "//div[@class='reqs-arrow']")


class WaitingPageLocators:
    """Локаторы ТОЛЬКО для окна ожидания машины"""
    
    SEARCHING_TITLE = (By.XPATH, "//*[text()='Поиск машины']")
    COUNTDOWN_TIMER = (By.XPATH, "//div[@class='order-header-time']")
    CANCEL_BUTTON = (By.XPATH, "//div[text()='Отменить']/preceding-sibling::button[@class='order-button']")
    DETAILS_BUTTON = (By.XPATH, "//div[text()='Детали']/preceding-sibling::button[@class='order-button']")


class CompletedOrderLocators:
    """Локаторы ТОЛЬКО для окна совершенного заказа"""
    
    ARRIVAL_TIME_TITLE = (By.XPATH, "//div[@class='order-header-title']")
    CAR_NUMBER = (By.XPATH, "//div[@class='order-number']")
    DRIVER_RATING = (By.XPATH, "//div[@class='order-btn-rating' and text()='4,9']")
    DRIVER_PHOTO = (By.XPATH, "//img[@src='/static/media/bender.e90e5089.svg']")
    
    # Кнопки в окне заказа
    ORDER_CANCEL_BUTTON = (By.XPATH, "//div[text()='Отменить']/..")
    ORDER_DETAILS_BUTTON = (By.XPATH, "//div[text()='Детали']/..")
    
    # Окно деталей
    TRIP_COST_VALUE = (By.XPATH, "//div[@class='o-d-sh' and contains(text(), 'Стоимость')]")


class DriveOrderLocators:
    """Локаторы ТОЛЬКО для заказа Драйва"""
    
    # Тарифы Драйв
    EVERYDAY_TARIFF = (By.XPATH, "//div[@class='tcard-title' and text()='Повседневный']")
    HIKING_TARIFF = (By.XPATH, "//div[@class='tcard-title' and text()='Походный']")
    LUXURY_TARIFF = (By.XPATH, "//div[@class='tcard-title' and text()='Роскошный']")
    
    # Кнопки
    ADD_LICENSE_BUTTON = (By.XPATH, "//div[@class='np-text' and text()='Добавить права']")
    BOOK_DRIVE_BUTTON = (By.XPATH, "//span[@class='smart-button-main' and text()='Ввести права и забронировать']")
    
    # Окно добавления прав
    FIRST_NAME_INPUT = (By.XPATH, "//input[@id='firstName']")
    LAST_NAME_INPUT = (By.XPATH, "//input[@id='lastName']")
    BIRTH_DATE_INPUT = (By.XPATH, "//input[@id='birthDate']")
    LICENSE_NUMBER_INPUT = (By.XPATH, "(//div[@class='card-number-input']//input[@id='number'])[1]")
    ADD_BUTTON = (By.XPATH, "//button[text()='Добавить']")
    
    # Окно подтверждения Драйва
    CAR_BOOKED_TITLE = (By.XPATH, "//div[text()='Машина забронирована']")