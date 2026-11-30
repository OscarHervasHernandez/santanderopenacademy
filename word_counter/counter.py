from collections import Counter

# Program to count words in a text file

#1. Ask the user for the path to a text file
file_path = input("Enter the path to a text file: ")

#2. Open the file and read the contents of the file
try:
    with open(file_path, "r") as file:
        contents = file.read()
except FileNotFoundError:
    print(f"The file '{file_path}' does not exist.")
    raise SystemExit(1)

#3. Split the text into words and count them
words = contents.split()
word_count = len(words)

print(f"Word count: {word_count}")

#5. Display the 10 most frequent words and their count
normalized_words = [word.lower() for word in words]
most_common = Counter(normalized_words).most_common(10)

print("10 most frequent words:")
for word, count in most_common:
    print(f"{word}: {count}")

