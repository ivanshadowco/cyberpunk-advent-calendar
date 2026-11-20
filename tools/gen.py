#!/usr/bin/env python3
"""Генератор лёгких мини-задач для календаря.

Пока умеет только base64-обёртки — этого хватает на половину дней первого уровня.
Запуск: python gen.py --day 2
"""
import argparse
import base64
import random

WORDS = [
    "neon", "rain", "chrome", "signal", "ghost", "protocol", "night",
    "circuit", "vendor", "kernel", "implant", "uplink",
]


def make_b64_task(day: int) -> str:
    rnd = random.Random(day)
    word = rnd.choice(WORDS) + "_" + rnd.choice(WORDS)
    token = f"cyber{{{word}}}".encode()
    encoded = base64.b64encode(token).decode()
    return (
        f"# День {day}\n\n"
        "В перехваченном пакете нашлась строка:\n\n"
        f"    {encoded}\n\n"
        "Декодируй её и получишь флаг формата `cyber{...}`.\n"
    )


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--day", type=int, required=True)
    args = p.parse_args()
    print(make_b64_task(args.day))


if __name__ == "__main__":
    main()
