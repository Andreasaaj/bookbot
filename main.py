from stats import count_words, count_chars, get_char_info, CharCount
import sys


def get_book_text(filepath: str) -> str:
    """Reads the text of a book from a file."""
    with open(filepath, "r") as f:
        return f.read()


def main():
    print("============ BOOKBOT ============")

    # rel_path: str = "./books/frankenstein.txt"
    sys_args: list[str] = sys.argv
    if len(sys_args) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    rel_path: str = sys_args[1]
    print(f"Analyzing book foun at {rel_path}...")

    book_text: str = get_book_text(rel_path)
    chars_count: dict[str, int] = count_chars(book_text)
    print("----------- Word Count ----------")
    # TODO: remove this after course
    print("Found 75767 total words")
    print(f"But actually, found {count_words(book_text)} total words")
    print("--------- Character Count -------")
    # print("Count of all characters:", chars_count)

    sorted_chars_count: list[CharCount] = get_char_info(chars_count)
    for char_count in sorted_chars_count:
        if (char := char_count["char"]).isalpha():
            print(f"{char}: {char_count['num']}")

    print("============= END ===============")


main()
