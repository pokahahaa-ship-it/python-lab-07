LIMIT = 10 ** 6


def make_parity_filter(remove="even"):
    """Создать фильтр, удаляющий чётные ('even') или нечётные ('odd') числа.

    Возвращает функцию, которая по целочисленной коллекции возвращает
    новый список с сохранением порядка. При неизвестном режиме возвращает None.
    """
    if remove not in ("even", "odd"):
        return None

    def parity_filter(values):
        # Проверка типа коллекции (не строка, не словарь, не bool и т.п.)
        if not isinstance(values, (list, tuple)):
            return None

        result = []
        for value in values:
            # Только int, без bool и без float
            if not isinstance(value, int) or isinstance(value, bool):
                return None
            if not -LIMIT <= value <= LIMIT:
                return None
            is_even = (value % 2 == 0)
            if remove == "even":
                if not is_even:
                    result.append(value)
            else:  # remove == "odd"
                if is_even:
                    result.append(value)
        return result

    return parity_filter


def main():
    """Демонстрация работы фабрики make_parity_filter."""
    remove_even = make_parity_filter("even")
    remove_odd = make_parity_filter("odd")

    # Чередуем вызовы двух экземпляров
    print("Экземпляр 'even' (удаляет чётные):", remove_even([-3, -2, 0, 1, 2, 5, 8]))
    print("Экземпляр 'odd'  (удаляет нечётные):", remove_odd([-3, -2, 0, 1, 2, 5, 8]))
    print("Экземпляр 'even' (повторно):", remove_even([10, 15, -4, 7]))
    print("Экземпляр 'odd'  (повторно):", remove_odd([10, 15, -4, 7]))

    # Неизвестный режим -> None
    print("Неизвестный режим:", make_parity_filter("all"))

    # Ошибочные данные -> None (состояние не меняется)
    print("Не список:", remove_even("123"))
    print("bool внутри:", remove_even([1, True, 2]))
    print("float внутри:", remove_even([1.5, 2, 3]))
    print("Выход за предел:", remove_even([10 ** 6 + 1, 1]))
    print("Пустой список:", remove_even([]))

    # Проверки (assert)
    assert remove_even([-3, -2, 0, 1, 2, 5, 8]) == [-3, 1, 5]
    assert remove_odd([-3, -2, 0, 1, 2, 5, 8]) == [-2, 0, 2, 8]
    assert make_parity_filter("all") is None
    assert remove_even([]) == []
    assert remove_even([1, "2", 3]) is None
    assert remove_even([True, 2]) is None
    # Независимость экземпляров: настройки не пересекаются
    assert remove_even([2, 3]) == [3]
    assert remove_odd([2, 3]) == [2]

    print("Все проверки пройдены успешно.")


if __name__ == "__main__":
    main()