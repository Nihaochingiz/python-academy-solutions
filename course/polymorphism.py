class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side

square = Square(4)

square.area()
# вернёт 16

shapes = [Rectangle(2, 3), Square(4)]
print([shapes[0].area(), shapes[1].area()])
# вернёт [6, 16]