import math
from datetime import datetime, timedelta

def distance_between_points(x1, y1, x2, y2):
    return round(math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2), 2)


# print(distance_between_points(0, 0, 3, 4))
# # вернёт 5.0

def add_days_to_date(date_str, days):
    ru_fromat_date = datetime.strptime(date_str, "%d.%m.%Y")
    result = ru_fromat_date + timedelta(days=days)
    return result.strftime("%d.%m.%Y")

print(add_days_to_date("31.12.2022", 5))
# вернёт "05.01.2023"