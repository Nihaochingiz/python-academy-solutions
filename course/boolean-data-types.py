def can_go_to_movies(has_ticket, has_money, is_discount_day):
    if has_ticket or has_money and is_discount_day:
        return True
    return False

print(can_go_to_movies(True, False, True))