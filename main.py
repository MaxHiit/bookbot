from stats import get_num_letters, get_num_words, get_report
import sys


def get_book_text(book_path):
    # Open and read tje contents of the specified book file
    with open(book_path) as f:
        file_content = f.read()
    return file_content


def main():
    # Ensure to add book path argument in command line 
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    # Book file path
    book_path = sys.argv[1]

    # Get book text
    text = get_book_text(book_path)

    # Get numbers of words
    words = get_num_words(text)

    # Get numbers of each letters
    letters = get_num_letters(text)

    # Get book report
    get_report(book_path, words, letters)


# Call the main function to execute the code
if __name__ == "__main__":
    main()
