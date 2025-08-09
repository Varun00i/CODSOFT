import random
import string

def generate_password(length, complexity):
    letters = string.ascii_letters
    digits = string.digits
    punctuation = string.punctuation

    if complexity == 1:
        characters == letters
    elif complexity == 2:
        characters == letters + digits
    elif complexity == 3:
        characters = letters + digits + punctuation
    else:
        print("Invalid complexity choice! Using letters only.")
        characters = letters

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

print("=== PASSWORD GENERATOR ===")
try:
    length = int(input("Enter password length: "))
    print("\nChoose complexity level:")
    print("1. Letters only")
    print("2. Letters and numbers")
    print("3. Letters, numbers, and symbols")
    complexity = int(input("Enter choice(1/2/3): "))

    if length <= 0:
        print("Password length must be greater than 0!")
    else:
        password = generate_password(length, complexity)
        print("\nGenerated Password:", password)
except ValueError:
    print("Invalid input! Please enter numeric values.")