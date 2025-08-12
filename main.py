import sys 
from stats import word_count, word_count_char, sort_word, dict_list

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

book_path = sys.argv[1]

def get_book_text(book_path):
    with open(book_path, "r") as f:
        return f.read()

try:
    text = get_book_text(book_path)
except FileNotFoundError:
    print(f"Error: Could not find file at '{book_path}'")
    sys.exit(1)

total_words = word_count(text)
wc_dict = word_count_char(text)
sorted_chars = dict_list(wc_dict)


print("============ BOOKBOT ============")
print(f"Analyzing book found at {book_path} ")
print("----------- Word Count ----------")
print(f"Found {total_words} total words")
print("--------- Character Count -------")

for item in sorted_chars:
    if item["char"].isalpha():
        print(f"{item['char']}: {item['num']}")

print("============= END ===============")


