def find_common_elements(list1, list2):
    common_elements = set(list1) & set(list2)
    return sorted(common_elements)



print(find_common_elements(
    ['apple', 'orange', 'banana', 'grape', 'melon'],
    ['orange', 'kiwi', 'melon', 'pear', 'grape'],
))
# вернёт ['grape', 'melon', 'orange']