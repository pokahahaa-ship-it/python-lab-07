LIMIT = 10 ** 6


def repeat_cycle(values, rounds):
    """Выдавать элементы списка целых чисел values, обходя его rounds раз.

    Для одного прохода используется yield from.
    Неверный тип или значение: генератор выдаёт None один раз и завершается.
    Пустой список или rounds == 0 дают пустой поток.
    """
    # Проверка rounds: целое, не bool, неотрицательное, в разумных пределах
    if isinstance(rounds, bool) or not isinstance(rounds, int):
        yield None
        return
    if rounds < 0 or rounds > LIMIT:
        yield None
        return

    # Проверка values: должна быть коллекцией (список/кортеж), не строкой и не словарём
    if not isinstance(values, (list, tuple)):
        yield None
        return

    # Проверка элементов: только int, не bool, конечные и по модулю <= LIMIT
    for value in values:
        if isinstance(value, bool) or not isinstance(value, int):
            yield None
            return
        if not -LIMIT <= value <= LIMIT:
            yield None
            return

    if not values or rounds == 0:
        return

    for _ in range(rounds):
        yield from values


def main():
    """Демонстрационные проверки генератора repeat_cycle."""
    print("1. Пример из условия [1, 2], 3:")
    print(list(repeat_cycle([1, 2], 3)))

    print("\n2. Обычный случай [10, 20], 2:")
    print(list(repeat_cycle([10, 20], 2)))

    print("\n3. Один проход [5, 6, 7], 1:")
    print(list(repeat_cycle([5, 6, 7], 1)))

    print("\n4. Пустой список:")
    print(list(repeat_cycle([], 5)))

    print("\n5. Нулевое число повторений:")
    print(list(repeat_cycle([1, 2, 3], 0)))

    print("\n6. Отрицательное число повторений:")
    print(list(repeat_cycle([1, 2], -1)))

    print("\n7. Неверный тип rounds (bool):")
    print(list(repeat_cycle([1, 2], True)))

    print("\n8. Неверный тип элемента (float):")
    print(list(repeat_cycle([1, 2.5, 3], 2)))

    print("\n9. Неверный тип элемента (bool):")
    print(list(repeat_cycle([1, True, 3], 2)))

    print("\n10. Выход за предел:")
    print(list(repeat_cycle([1, 10 ** 6 + 1], 2)))

    print("\n11. Строка вместо списка:")
    print(list(repeat_cycle("12", 2)))

    # Проверки (assert)
    assert list(repeat_cycle([1, 2], 3)) == [1, 2, 1, 2, 1, 2]
    assert list(repeat_cycle([], 3)) == []
    assert list(repeat_cycle([1, 2], 0)) == []
    assert list(repeat_cycle([1, 2], -1)) == [None]
    assert list(repeat_cycle([1, 2], True)) == [None]
    assert list(repeat_cycle([1, 2.5], 2)) == [None]
    assert list(repeat_cycle([1, True], 2)) == [None]
    assert list(repeat_cycle("12", 2)) == [None]

    # Граничная длина 100
    data = list(range(100))
    assert list(repeat_cycle(data, 2)) == data * 2

    print("\nВсе проверки пройдены.")


if __name__ == "__main__":
    main()