def make_counter(start=0, step=1):
    """Создать счётчик, который при каждом вызове прибавляет шаг."""
    current = start

    def advance():
        nonlocal current
        current += step
        return current

    return advance


def main():
    first = make_counter(0, 2)
    second = make_counter(10, -1)
    results = (first(), second(), first(), second(), first())
    print(results)
    assert results == (2, 9, 4, 8, 6)


if __name__ == "__main__":
    main()