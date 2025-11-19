import secrets
import string

def generate_password(length, use_symbols=True, use_numbers=True):
    if not isinstance(length, int) or length <= 0:
        raise ValueError("length must be a positive integer")
    characters = string.ascii_letters  # a-z, A-Z
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if not characters:
        raise ValueError("No character sets selected (letters/numbers/symbols)")

    # Use secrets.choice for cryptographic randomness
    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password

if __name__ == "__main__":
    print("--- Secure Password Generator ---")
    try:
        length = int(input("Enter password length: ").strip())
        nums = input("Include numbers? (y/n): ").strip().lower() == 'y'
        syms = input("Include symbols? (y/n): ").strip().lower() == 'y'
        
        # Use keyword args to avoid accidental ordering mistakes
        pwd = generate_password(length, use_symbols=syms, use_numbers=nums)
        print(f"\nYour Password: {pwd}")
    except ValueError as e:
        print("Error:", e)
    except KeyboardInterrupt:
        print("\nCancelled by user.")