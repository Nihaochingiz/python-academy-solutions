def sort_by_last_digit(numbers):
    # допишите key с лямбда-функцией
    return sorted(numbers, key=lambda number: number % 10)

print(sort_by_last_digit([23, 41, 5, 17]))



# students = [
#     {"name": "Alice", "grade": 85},
#     {"name": "Bob", "grade": 92},
#     {"name": "Charlie", "grade": 78},
# ]
#
# sorted_by_grade = sorted(students, key=lambda student: student["grade"], reverse=True)
# for student in sorted_by_grade:
#     print(f"{student['name']}: {student['grade']}")
# Bob: 92
# Alice: 85
# Charlie: 78