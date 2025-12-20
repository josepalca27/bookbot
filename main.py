from stats import count_words, character_count, sorted_chars, sort_on
import sys

def get_book_text(file_path):

    with open(file_path) as f:
        content = f.read()
    return content



def main():

    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    #print("Analyzing book found at books/frankenstein.txt...")

    print("----------- Word Count ----------")
    print(f"Found {count_words(get_book_text(sys.argv[1]))} total words")
    print("-------- Character Count -------")
    for item in sorted_chars(character_count(get_book_text(sys.argv[1]))):
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")
    

main()