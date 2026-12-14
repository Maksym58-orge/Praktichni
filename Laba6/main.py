from decorators import check_multiple_of_10


@check_multiple_of_10
def multiply(a, b):
    """Повертає добуток двох чисел."""
    return a * b


if __name__ == "__main__":
    x = int(input("Введіть перше число: "))
    y = int(input("Введіть друге число: "))
    result = multiply(x, y)
    print(f"Результат: {result}")