# String Manipulator
# This program performs different string operations on a user-entered sentence.

def string_manipulator():
    try:
        # Take input from user
        user_sentence = input("Enter a sentence: ")

        # Validate input (avoid empty or only spaces)
        if user_sentence.strip() == "":
            print("Error: Please enter a valid sentence.")
            return

        # Original sentence
        original_sentence = user_sentence

        # Character counts
        total_characters_with_spaces = len(original_sentence)
        total_characters_without_spaces = len(original_sentence.replace(" ", ""))

        # Word count
        words_list = original_sentence.split()
        total_words = len(words_list)

        # Case conversions
        uppercase_sentence = original_sentence.upper()
        lowercase_sentence = original_sentence.lower()
        title_case_sentence = original_sentence.title()

        # First and last word
        first_word = words_list[0]
        last_word = words_list[-1]

        # Reverse the sentence
        reversed_sentence = original_sentence[::-1]

        # Display results
        print("\nOriginal:", original_sentence)
        print("Characters (with spaces):", total_characters_with_spaces)
        print("Characters (without spaces):", total_characters_without_spaces)
        print("Words:", total_words)
        print("UPPERCASE:", uppercase_sentence)
        print("lowercase:", lowercase_sentence)
        print("Title Case:", title_case_sentence)
        print("First word:", first_word)
        print("Last word:", last_word)
        print("Reversed:", reversed_sentence)

    except Exception as error:
        # Handle unexpected errors
        print("An error occurred:", error)


string_manipulator()