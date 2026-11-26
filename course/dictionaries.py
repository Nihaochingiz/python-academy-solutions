def create_lookup_dictionary(names, grades):
    lookup_dictionary = {}
    # i - это число, (0, 1, 2) - позиция студента в списке
    # grades[i] - это элемент списка grades, взятый по индексу i
    for i,name in enumerate(names):
        lookup_dictionary[name] = grades[i]
    return lookup_dictionary


# print(create_lookup_dictionary(['John', 'Mary', 'Kate'], [90, 75, 80]))


def count_frequency(text):
    words = text.split()
    counts = {}
    for word in words:
        if word in counts:
            counts[word] = counts[word] + 1
        else:
            counts[word] = 1
    return counts

print(count_frequency('the quick brown fox jumps over the lazy dog fox'))
# вернёт {'the': 2, 'quick': 1, 'brown': 1, 'fox': 2, 'jumps': 1, 'over': 1, 'lazy': 1, 'dog': 1})