class Person:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value >= 0 and value <= 120:
            self._age = value

p = Person("Анна", 25)
p.age = 30
print(p.age)
# вернёт 30

p = Person("Иван", 20)
p.age = 150
print(p.age)
# вернёт 20