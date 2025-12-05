def get_book_word_count(book_text):
    return len(book_text.split())

def get_letter_counts(book_text):
    counts = {}
    for char in book_text:
        char = char.lower()
        if char not in counts:
            counts[char] = 0
        counts[char] += 1
    return counts

def sort_counts_on(items):
    return items["num"]

def get_sorted_counts(counts):
    sorted_counts = []
    for char in counts:
        sorted_counts.append({"name": char, "num": counts[char]})
    sorted_counts.sort(reverse=True, key=sort_counts_on)
    return sorted_counts

