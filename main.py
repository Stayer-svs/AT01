def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

# Новая функция для остатка от деления
def mod(a, b):
    if b == 0:
        raise ValueError("Деление на ноль невозможно.")
    return a % b
