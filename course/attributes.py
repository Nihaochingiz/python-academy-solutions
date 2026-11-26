class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y


    def __str__(self):
        return f'Vector({self.x}, {self.y})'


    def __eq__(self, other):
        if self.x == other.x and self.y == other.y:
            return True
        else:
            return False

        

