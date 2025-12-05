import sys

from stats import get_book_word_count, get_letter_counts, get_sorted_counts

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    text = get_book_text(sys.argv[1])
    num_words = get_book_word_count(text)
    letter_counts = get_letter_counts(text)
    sorted_counts = get_sorted_counts(letter_counts)
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for count in sorted_counts:
        if not count["name"].isalpha():
            continue
        print(f"{count["name"]}: {count["num"]}")

main()
