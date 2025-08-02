import random
import string

def generate_password():
    length = 12  # fixed length

    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits

    # At least one of each type
    password_chars = [
        random.choice(lower),
        random.choice(upper),
        random.choice(digits)
    ]

    # Fill the rest randomly
    all_chars = lower + upper + digits
    for _ in range(length - 3):
        password_chars.append(random.choice(all_chars))

    # Shuffle and return
    random.shuffle(password_chars)
    return ''.join(password_chars)

# Generate and print
print("Generated Password:", generate_password())
