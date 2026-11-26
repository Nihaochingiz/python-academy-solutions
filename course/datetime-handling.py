from datetime import datetime

def format_date(date_str):
    # Ваш код здесь
    parsed_date = datetime.strptime(date_str, '%Y-%m-%d')
    formatted_date = parsed_date.strftime("%d.%m.%Y")
    return formatted_date

def days_difference(date1_str, date2_str):
    formatted_date_one = datetime.strptime(date1_str, '%Y-%m-%d').date()
    formatted_date_two = datetime.strptime(date2_str, '%Y-%m-%d').date()
    result = formatted_date_one - formatted_date_two
    return abs(result.days)


print(days_difference('2024-01-15', '2024-01-22'))
# вернёт 7

# print(format_date("2024-01-15"))