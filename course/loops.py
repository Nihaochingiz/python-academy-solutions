def sum_even_numbers(n):
    total = 0
    for i in range(1,n + 1):
        if i % 2 == 0:
            total += i
    return total

# print(sum_even_numbers(10))


def build_triangle(n):
    triangle = ''
    for i in range(1, n + 1):
        if i > 1:
            triangle += '\n'
        triangle += '*' * i
    return triangle

print(build_triangle(3))

