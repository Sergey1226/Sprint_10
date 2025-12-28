import re

def extract_first_number(text):
    numbers = re.findall(r'\d+', str(text))
    return numbers[0] if numbers else None

def extract_numbers(text):
    return re.findall(r'\d+', str(text))