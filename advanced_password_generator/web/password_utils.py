import random
import string

class Options:
    def __init__(self, length=12, use_lower=True, use_upper=True, use_digits=True, use_symbols=True):
        self.length = length
        self.use_lower = use_lower
        self.use_upper = use_upper
        self.use_digits = use_digits
        self.use_symbols = use_symbols

def generate_password(options: Options) -> str:
    char_set = ""
    if options.use_lower:
        char_set += string.ascii_lowercase
    if options.use_upper:
        char_set += string.ascii_uppercase
    if options.use_digits:
        char_set += string.digits
    if options.use_symbols:
        char_set += "!@#$%^&*()-_=+[]{}|;:,.<>?/"

    if not char_set:
        return "Please select at least one character type."

    return ''.join(random.choice(char_set) for _ in range(options.length))

def estimate_strength(password: str) -> str:
    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?/" for c in password)

    score = sum([has_upper, has_lower, has_digit, has_symbol])

    if length >= 12 and score == 4:
        return "Strong"
    elif length >= 8 and score >= 3:
        return "Medium"
    else:
        return "Weak"
