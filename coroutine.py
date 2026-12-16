class ResetStats(Exception):
    """Отдельный сигнал сброса накопленных измерений."""


def running_stats(events):
    """Принимать измерения, выдавать накопленные показатели."""
    count = 0
    total = 0
    try:
        while True:
            try:
                value = yield count, total
            except ResetStats:
                count, total = 0, 0
                continue

            if value is None:
                return count, total
            count += 1
            total += value
    finally:
        events.append("сеанс завершён")


def main():
    events = []
    stream = running_stats(events)
    print(next(stream))          # (0, 0)
    print(stream.send(8))        # (1, 8)
    print(stream.send(-2))       # (2, 6)
    print(stream.throw(ResetStats()))  # (0, 0)
    print(stream.send(7))        # (1, 7)

    try:
        stream.send(None)
    except StopIteration as error:
        print(f"Итог: {error.value}")   # Итог: (1, 7)
        assert error.value == (1, 7)
    else:
        raise AssertionError("Сеанс должен завершиться")

    assert events == ["сеанс завершён"]

    second = running_stats(events)
    next(second)
    second.send(100)
    second.close()
    assert next(second, "конец") == "конец"
    assert events == ["сеанс завершён", "сеанс завершён"]
    print(events)


if __name__ == "__main__":
    main()