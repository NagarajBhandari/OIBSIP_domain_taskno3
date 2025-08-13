import random
import string

def generate_password(length=12, use_letters=True, use_numbers=True, use_symbols=True):
    characters = ""
    if use_letters:
        characters += string.ascii_letters
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if not characters:
        raise ValueError("No character sets selected! Enable letters, numbers, or symbols.")

    # Generate password
    password = "".join(random.choice(characters) for _ in range(length))
    return password

if __name__ == "__main__":
    print("=== Random Password Generator ===")

    # Get length from user
    length = int(input("Enter password length: "))

    # Get preferences
    use_letters = input("Include letters? (y/n): ").strip().lower() == "y"
    use_numbers = input("Include numbers? (y/n): ").strip().lower() == "y"
    use_symbols = input("Include symbols? (y/n): ").strip().lower() == "y"

    # Generate and display password
    try:
        password = generate_password(length, use_letters, use_numbers, use_symbols)
        print(f"\nYour generated password: {password}")
    except ValueError as e:
        print(f"Error: {e}")
