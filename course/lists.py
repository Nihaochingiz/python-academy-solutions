def get_first_last_third(numbers):
    result = []
    first = numbers[0]
    last = numbers[-1]
    result.append(first)
    result.append(last)
    if len(numbers) > 2:
        result.append(numbers[2])
    else:
        result.append("No third element")
    return result


# print(get_first_last_third([10, 20, 30, 40, 50]))
# # вернёт [10, 50, 30])
# print(get_first_last_third([5, 10]))


def modify_list(numbers):
    # Ваш код здесь
    numbers.append(100)
    numbers.pop(0)
    return numbers

print(modify_list([10, 20, 30, 40]))
# вернёт [20, 30, 40, 100])
