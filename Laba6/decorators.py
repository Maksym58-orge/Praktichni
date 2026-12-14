from functools import wraps


def check_multiple_of_10(func):
    """Декоратор: якщо результат функції кратний 10, виводить повідомлення."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, (int, float)) and result % 10 == 0:
            print("Кратно 10!")
        return result

    return wrapper