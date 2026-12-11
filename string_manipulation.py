
# Matthew Cires
# CMP 131
# Week 12
# Lab 1
# String Manipulation
# Date: 12/11/2026

# Main function
def main():

    print("-----------------------------------")
    print("STRING MANIPULATION PROGRAM")
    print("-----------------------------------")

    # Ask the user to enter a sentence
    original = input("Enter a sentence or phrase: ")

    # Validate the user's input
    while original.strip() == "":
        print("Error: Input cannot be empty.")
        original = input("Enter a sentence or phrase: ")

    # Remove unnecessary spaces
    sentence = original.strip()

    print("\nOriginal string:", repr(original))
    print("Stripped string:", repr(sentence))

    # Display characters and string length
    print("\nSTRING INFORMATION")
    print("First character:", sentence[0])
    print("Last character:", sentence[-1])
    print("Number of characters:", len(sentence))

    # Display string slices
    print("\nSTRING SLICES")
    print("First five characters:", sentence[:5])
    print("Last five characters:", sentence[-5:])
    print("Characters from index 2 through 6:", sentence[2:7])

    # Convert uppercase and lowercase
    print("\nLETTER CASE")
    print("Uppercase:", sentence.upper())
    print("Lowercase:", sentence.lower())

    # Ask the user for replacement text
    old = input("\nEnter the text you want to replace: ")
    new = input("Enter the replacement text: ")

    # Replace selected text
    modified = sentence.replace(old, new)

    if old not in sentence:
        print("No matching text was found.")

    print("Original string:", sentence)
    print("Modified string:", modified)

    # Split the sentence into words
    words = sentence.split()

    print("\nWORDS")
    print("Words:", words)
    print("Number of words:", len(words))

    # Display each word using a loop
    print("\nINDIVIDUAL WORDS")

    for i in range(len(words)):
        print("Word", i + 1, ":", words[i])

    # Display completion message
    print("\nString manipulation completed successfully.")


# Start the program
main()
