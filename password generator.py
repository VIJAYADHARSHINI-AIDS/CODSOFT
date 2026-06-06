import random
import string

print("viji's Password Generator")
length = int(input("Enter password length: "))

characters = ""

if input("Include letters? (y/n): ").lower() == "y":
    characters += string.ascii_letters

if input("Include numbers? (y/n): ").lower() == "y":
    characters += string.digits

if input("Include special characters? (y/n): ").lower() == "y":
    characters += string.punctuation

if characters == "":
    print("Please select at least one character type.")
else:
    password = ""
    for i in range(length):
        password += random.choice(characters)
        
    print("Generated Password:", password)
    print("Thanks for using me!")