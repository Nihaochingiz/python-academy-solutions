def calculate_stats(a, b):
    sum = a + b
    prod = a * b
    avg = sum / 2
    return (sum, prod, avg)

print(calculate_stats(5, 7))
# вернёт (12, 35, 6.0))