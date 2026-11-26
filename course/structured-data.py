import json


def student_names(text):
    names = []
    j = json.loads(text)
    for i in j:
        names.append(i['name'])
    return names


    return names
text = '[{"name": "Иван", "score": 85}, {"name": "Мария", "score": 92}]'
print(student_names(text))
# вернёт ['Иван', 'Мария'])