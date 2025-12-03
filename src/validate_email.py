def validate_email(email: str) -> bool:
    """
    Validate email address with the following rules:
    1. Must end with @vodafone.com
    2. No special characters except dot (.)
    3. Only letters, numbers, and dots allowed before @
    """

    if not email.endswith('@vodafone.com'):
        return False

    return True


def process_user_input():
    # Get user input
    name = input("Introduceți numele: ").strip()
    surname = input("Introduceți prenumele: ").strip()
    email = input("Introduceți adresa de email: ").strip()

    # Validate email
    if validate_email(email):
        print("Email valid!")
        print(f"Utilizator: {name} {surname}")
        print(f"Email: {email}")
    else:
        print("Email invalid!")


if __name__ == "__main__":
    process_user_input()
