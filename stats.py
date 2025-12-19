from collections import Counter
from typing import TypedDict


class CharCount(TypedDict):
    char: str
    num: int


def count_words(text: str) -> int:
    new_text: str = ""
    for c in text:
        if c.isalpha() or c == " ":
            new_text += c
        elif c not in ["-", "—", "´", ".", "'"]:
            new_text += " "
    split_text: list[str] = new_text.split(str(" "))
    filtered_text: list[str] = [word for word in split_text if word]
    counter: int = len(filtered_text)

    return counter


def count_chars(text: str) -> dict[str, int]:
    counter = Counter()
    for c in text:
        counter[c.lower()] += 1

    return counter


def sort_on(item: tuple[str, int]) -> int:
    return item[1]


def get_char_info(char_count: dict[str, int]) -> list[CharCount]:
    # sort by count
    sorted_char_count: list[tuple[str, int]] = sorted(
        list(char_count.items()), key=sort_on, reverse=True
    )
    chars_dict: list[CharCount] = [
        {"char": char, "num": count} for (char, count) in sorted_char_count
    ]

    return chars_dict
