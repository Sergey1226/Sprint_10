import random
import string
from datetime import datetime
from utils.test_data import CATEGORIES, CONDITIONS, CITIES


def generate_unique_email(prefix="user"):    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    random_str = ''.join(random.choices(string.ascii_lowercase, k=6))
    return f"{prefix}_{timestamp}_{random_str}@test.com"


def generate_random_string(length=10, letters_only=False):
    if letters_only:
        chars = string.ascii_letters
    else:
        chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))


def generate_random_title(prefix="Объявление"):
    adjectives = ["Новое", "Срочно", "Отличное", "Уникальное", "Популярное"]
    nouns = ["предложение", "объявление", "товар", "услуга"]
    return f"{random.choice(adjectives)} {prefix} {generate_random_string(5, True)}"


def generate_random_description():
    descriptions = [
        "Отличное состояние, почти не использовалось.",
        "Срочная продажа в связи с переездом.",
        "Качественный товар от проверенного производителя.",
        "Уникальное предложение, аналогов нет на рынке.",
        "Идеально подходит для домашнего использования."
    ]
    return f"{random.choice(descriptions)} {generate_random_string(20)}"


def generate_random_price(min_price=100, max_price=100000):
    return random.randint(min_price, max_price)


def generate_ad_data():
    return {
        "name": generate_random_title(),
        "category": random.choice(CATEGORIES),
        "condition": random.choice(CONDITIONS),
        "city": random.choice(CITIES),
        "description": generate_random_description(),
        "price": str(generate_random_price(100, 10000)),
    }