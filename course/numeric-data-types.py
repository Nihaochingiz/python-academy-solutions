import math

def divide_numbers(a, b):
    first_number = a // b
    second_number = a / b
    return [first_number, second_number]

# print(divide_numbers(15, 4))


def round_sqrt_floor(a, b, c):
    # Ваш код здесь
    a_ = round(a, 2)
    b_ = math.sqrt(b)  # 4.0
    c_ = math.floor(c)
    return [a_, b_, c_]


print(round_sqrt_floor(3.14159, 16, 5.8))