from functools import wraps
from time import perf_counter


def timed(label):
    """Фабрика таймера измерения времени с заданной подписью."""
    def decorate(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start = perf_counter()
            try:
                return func(*args, **kwargs)
            finally:
                elapsed = perf_counter() - start
                print(f"{label}: {elapsed:.6f} с")
        return wrapper
    return decorate


@timed("Вычисление отношения")
def ratio(numerator, denominator):
    """Вернуть частное двух чисел."""
    return numerator / denominator


def main():
    result = ratio(9, 3)
    print(f"Результат: {result}")
    assert result == 3.0
    assert ratio.__name__ == "ratio"
    assert ratio.__doc__ == "Вернуть частное двух чисел."

    try:
        ratio(9, 0)
    except ZeroDivisionError:
        print("Ожидаемое деление на ноль")
    else:
        raise AssertionError("Ожидалось деление на ноль")


if __name__ == "__main__":
    main()