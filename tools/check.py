#!/usr/bin/env python3
"""Проверка ответа пользователя для задачи дня.

Использование:
    python check.py <день> <ответ>

Флаги имеют формат cyber{...}. Сравнение без учёта регистра и пробелов по краям.
"""
import sys

EXPECTED = {
    1: "cyber{first_light}",
    2: "cyber{b64_is_not_encryption}",
    3: "cyber{follow_the_header}",
}


def normalize(value: str) -> str:
    return value.strip().lower()


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    try:
        day = int(sys.argv[1])
    except ValueError:
        print("День должен быть числом")
        return 2
    answer = sys.argv[2]

    expected = EXPECTED.get(day)
    if expected is None:
        print(f"Для дня {day} пока нет эталонного ответа")
        return 1

    if normalize(answer) == normalize(expected):
        print("Верно. Держи звёздочку на ёлку ⭐")
        return 0

    print("Не то. Попробуй ещё раз.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
