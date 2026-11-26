# 1. импортируйте здесь модуль math
import math

def circle_area(radius):
    result =  math.pi * radius * radius
    return round(result, 2)

print(circle_area(1))