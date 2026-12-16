def read_batches(batches):
    """Поочерёдно выдать элементы каждого пакета."""
    for batch in batches:
        yield from batch


def above_threshold(values, threshold):
    """Выдать значения строго превышающие порог."""
    for value in values:
        if value > threshold:
            yield value


def main():
    batches = [[18, 22], [], [20, 25, 21]]
    stream = above_threshold(read_batches(batches), 20)

    first = next(stream)
    rest = list(stream)
    print(f"Первое значение: {first}")
    print(f"Остаток: {rest}")
    print(f"Повторный обход: {list(stream)}")

    assert first == 22
    assert rest == [25, 21]
    assert next(stream, None) is None


if __name__ == "__main__":
    main()