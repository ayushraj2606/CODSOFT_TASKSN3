
import secrets
import string


def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    characters = ""

    required_characters = []

    if use_upper:
        characters += string.ascii_uppercase
        required_characters.append(secrets.choice(string.ascii_uppercase))

    if use_lower:
        characters += string.ascii_lowercase
        required_characters.append(secrets.choice(string.ascii_lowercase))

    if use_digits:
        characters += string.digits
        required_characters.append(secrets.choice(string.digits))

    if use_symbols:
        symbols = "!@#$%^&*()-_=+[]{}?"
        characters += symbols
        required_characters.append(secrets.choice(symbols))

    if not characters:
        raise ValueError("Please select at least one character type.")

    if length < len(required_characters):
        raise ValueError("Password length is too short for selected options.")

    remaining = [
        secrets.choice(characters)
        for _ in range(length - len(required_characters))
    ]

    password_characters = required_characters + remaining
    secrets.SystemRandom().shuffle(password_characters)

    return "".join(password_characters)


def password_strength(length, use_upper, use_lower, use_digits, use_symbols):
    selected_types = sum([use_upper, use_lower, use_digits, use_symbols])

    if length >= 16 and selected_types >= 3:
        return "Strong"

    elif length >= 10 and selected_types >= 2:
        return "Medium"

    return "Weak"


def main():
    print("=" * 45)
    print("       PROFESSIONAL PASSWORD GENERATOR")
    print("=" * 45)

    while True:
        try:
            length = int(input("\nEnter password length (minimum 4): "))

            if length < 4:
                print("Password length must be at least 4.")
                continue

            if length > 128:
                print("Maximum password length is 128.")
                continue

            break

        except ValueError:
            print("Please enter a valid whole number.")

    print("\nChoose character types (y/n):")

    use_upper = input("Include uppercase letters? ").lower() == "y"
    use_lower = input("Include lowercase letters? ").lower() == "y"
    use_digits = input("Include numbers? ").lower() == "y"
    use_symbols = input("Include special characters? ").lower() == "y"

    if not any([use_upper, use_lower, use_digits, use_symbols]):
        print("\nError: Select at least one character type.")
        return

    try:
        count = int(input("\nHow many passwords do you want? "))

        if not 1 <= count <= 20:
            print("Please choose between 1 and 20 passwords.")
            return

        print("\n" + "=" * 45)
        print("          GENERATED PASSWORDS")
        print("=" * 45)

        for number in range(1, count + 1):
            password = generate_password(
                length, use_upper, use_lower, use_digits, use_symbols
            )

            strength = password_strength(
                length, use_upper, use_lower, use_digits, use_symbols
            )

            print(f"\nPassword {number}: {password}")
            print(f"Strength estimate: {strength}")

        print("\n" + "=" * 45)
        print("       Password generation completed!")
        print("=" * 45)

    except ValueError as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
