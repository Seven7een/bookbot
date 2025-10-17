import sys

from stats import get_total_words, get_character_counts, get_separate_dicts

def get_book_text(book_path):
    
    contents = ""
    
    with open(book_path) as f:
        contents = f.read()

    return contents



if __name__ == "__main__":

    if len(sys.argv) != 2:
        print(f"Usage: python3 {sys.argv[0]} <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    

    print("============ BOOKBOT ============")

    try:
        book_text = get_book_text(book_path)
    

        print(f"Analyzing book found at: {book_path}...") 

        print("----------- Word Count ----------")

        print(f"Found {get_total_words(book_text)} total words")

        print("----------- Word Count ----------")

        sorted_dicts = get_separate_dicts(get_character_counts(book_text))

        for e in sorted_dicts:
            print(f"{e["char"]}: {e["num"]}")
        
        print("============= END ===============")
    except Exception as e:
        print(f"Caught exception: {e}")
