import random
import string

print("===== PASSWORD GENERATOR =====")

length = int(input("Enter password length: "))

use_upper = input("Include uppercase letters? (y/n): ").lower()
use_lower = input("Include lowercase letters? (y/n): ").lower()
use_numbers = input("Include numbers? (y/n): ").lower()
use_symbols = input("Include symbols? (y/n): ").lower()

characters = ""

if use_upper == "y":
    characters += string.ascii_uppercase

if use_lower == "y":
    characters += string.ascii_lowercase

if use_numbers == "y":
    characters += string.digits

if use_symbols == "y":
    characters += string.punctuation

if len(characters) == 0:
    print("Please select at least one character type.")
else:
    password = ""

    for i in range(length):
        password += random.choice(characters)

    print("\nGenerated Password:")
    print(password)
