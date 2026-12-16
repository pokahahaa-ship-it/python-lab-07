from functools import wraps


MORSE = {
    "а": ".-",    "б": "-...",  "в": ".--",   "г": "--.",
    "д": "-..",   "е": ".",     "ё": ".",     "ж": "...-",
    "з": "--..",  "и": "..",    "й": ".---",  "к": "-.-",
    "л": ".-..",  "м": "--",    "н": "-.",    "о": "---",
    "п": ".--.",  "р": ".-.",   "с": "...",   "т": "-",
    "у": "..-",   "ф": "..-.",  "х": "....",  "ц": "-.-.",
    "ч": "---.",  "ш": "----",  "щ": "--.-",  "ъ": "--.--",
    "ы": "-.--",  "ь": "-..-",  "э": "..-..", "ю": "..--",
    "я": ".-.-",
}


def normalize(text):
    """Привести строку к нижнему регистру и схлопнуть пробелы."""
    return " ".join(text.lower().split())


def morse_decorator(word_sep=" / "):
    """Фабрика декоратора: переводит нормализованный текст в азбуку Морзе.

    word_sep — разделитель между словами (по умолчанию ' / ').
    При неверной настройке фабрика возвращает None.
    """
    if not isinstance(word_sep, str) or not word_sep:
        return None

    def decorate(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if not args and not kwargs:
                return None
            try:
                text = func(*args, **kwargs)
            except Exception:
                return None
            if text is None:
                return None
            if not isinstance(text, str):
                return None

            words = text.split()
            encoded_words = []
            for word in words:
                codes = []
                for ch in word:
                    code = MORSE.get(ch)
                    if code is None:
                        return None
                    codes.append(code)
                encoded_words.append(" ".join(codes))
            return word_sep.join(encoded_words)

        return wrapper

    return decorate


@morse_decorator()
def to_morse(text):
    """Нормализовать строку и перевести в азбуку Морзе."""
    return normalize(text)


def main():
    """Демонстрационные проверки декоратора."""
    print("Пример 'Привет мир':", to_morse("Привет мир"))
    print("Пример 'Привет, мир!':", to_morse("Привет, мир!"))
    print("Пример '  А   Б  ':", to_morse("  А   Б  "))
    print("Пустая строка:", repr(to_morse("")))
    print("Неизвестный символ:", to_morse("Привет, мир"))
    print("Неверный тип:", to_morse(123))

    # Настройка фабрики
    custom = morse_decorator(word_sep=" | ")
    assert custom is not None
    assert morse_decorator(word_sep="") is None
    assert morse_decorator(word_sep=123) is None

    # Метаданные сохранены
    assert to_morse.__name__ == "to_morse"
    assert to_morse.__doc__ == "Нормализовать строку и перевести в азбуку Морзе."

    # Позиционный и именованный вызов
    assert to_morse("АБ") == ".- -..."
    assert to_morse(text="аб") == ".- -..."
    assert to_morse("") == ""
    assert to_morse("Привет, мир") is None
    assert to_morse(123) is None

    # Буква ё совпадает с е
    assert to_morse("ё") == "."
    assert to_morse("е") == "."

    # Пользовательская настройка разделителя слов
    @custom
    def norm(text):
        return normalize(text)

    assert norm("А Б") == ".- | -..."

    print("Все проверки пройдены.")


if __name__ == "__main__":
    main()