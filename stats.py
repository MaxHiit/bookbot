def get_num_words(text):
    # Split the text into words and count the number of words
    words = text.split()
    return len(words)

def get_num_letters(text):
    # Count the frequency of each character in the text
    non_duplicate_letters = text.lower()
    letters_dict = {}
    for letter in non_duplicate_letters:
        if letter in letters_dict:
            letters_dict[letter] += 1
        else:
            letters_dict[letter] = 1
    return letters_dict

def get_report(book_path, words_count, letters):
    # Generate a report including word count and letter frequency
    letters_list = []

    for letter in letters:
        if not letter.isalpha():
            continue
        letters_list.append({"char": letter, "num": letters[letter]})
    letters_list.sort(key=lambda x: x["num"], reverse=True)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {words_count} total words")
    print("----------- Character Count ----------")
    for item in letters_list:
        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")
