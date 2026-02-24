# Comprehensive Text Analysis Utility
# This program provides multiple functions to dissect and analyze text properties and frequency.

# 1. Count number of words
def count_words(text):
    words = text.split()
    return len(words)

# 2. Count number of vowels
def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

# 3. Count number of consonants
def count_consonants(text):
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        # Check if character is alphabet and not a vowel
        if char.isalpha() and char not in vowels:
            count += 1
    return count

# 4. Reverse the text
def reverse_text(text):
    return text[::-1]

# 5. Check if text is palindrome (ignoring case and spaces)
def is_palindrome(text):
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]

# 6. Remove vowels from text
def remove_vowels(text):
    vowels = "aeiouAEIOU"
    result = ""
    for char in text:
        if char not in vowels:
            result += char
    return result

# 7. Word frequency dictionary
def word_frequency(text):
    words = text.lower().split()
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
    return frequency

# 8. Find longest word
def longest_word(text):
    words = text.split()
    if not words:
        return ""
    longest = max(words, key=len)
    return longest

# 9. Main function to analyze text
def analyze_text(text):
    print("\n=== TEXT ANALYSIS ===")

    print("Words:", count_words(text))
    print("Vowels:", count_vowels(text))
    print("Consonants:", count_consonants(text))
    print("Reversed:", reverse_text(text))

    palindrome_result = "Yes" if is_palindrome(text) else "No"
    print("Palindrome:", palindrome_result)

    print("Without vowels:", remove_vowels(text))

    longest = longest_word(text)
    if longest:
        print(f"Longest word: {longest} ({len(longest)} letters)")
    else:
        print("Longest word: None")

    freq = word_frequency(text)
    if freq:
        formatted_freq = ", ".join([f"{word}: {count}" for word, count in freq.items()])
        print("Word Frequency:", formatted_freq)
    else:
        print("Word Frequency: None")

# ---------------- Program Execution ----------------

try:
    user_text = input("Enter text: ")

    if user_text.strip() == "":
        print("Text cannot be empty.")
    else:
        analyze_text(user_text)

except Exception as error:
    print("Something went wrong:", error)