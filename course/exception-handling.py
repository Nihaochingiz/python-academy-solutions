def parse_int(text):
    try:
        return int(text)
    except ValueError:
        return None

    print(parse_int(42))
    # вернёт 42

    print(parse_int("abc"))
    # вернёт None