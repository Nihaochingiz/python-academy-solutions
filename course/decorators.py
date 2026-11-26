def shout(func):
    def wrapper(*args, **kwargs):
        # 1. вызовите func(*args, **kwargs), сохраните результат
        # 2. верните результат в верхнем регистре с «!» на конце
        result = func(*args, **kwargs)
        return f"{result.upper()}!"
    return wrapper

@shout
def repeat(text, times=1):
    return text * times



print(repeat("ha", times=3))
# вернёт 'HAHAHA!'