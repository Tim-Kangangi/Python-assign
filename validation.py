import re


def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_phone(phone):
    pattern = r'^07[0-9]{8}$'
    cleaned = phone.replace(" ", "").replace("-", "").replace("(", "").replace(")", "")
    return bool(re.match(pattern, cleaned))


def validate_password(password):
    if len(password) < 8:
        return False

    has_letter = bool(re.search(r'[a-zA-Z]', password))
    has_number = bool(re.search(r'[0-9]', password))

    return has_letter and has_number


def display_rules():
    print("\nVALIDATION RULES")
    print("=" * 40)
    print("Email    : name@domain.com")
    print("Phone    : 07XXXXXXXX")
    print("Password : At least 8 characters with letters and numbers")
    print("=" * 40)


def get_user_data():
    print("\nUSER REGISTRATION")

    while True:
        email = input("Enter email: ").strip()
        if validate_email(email):
            break
        print("Invalid email.")
        if input("Try again? (y/n): ").lower() != "y":
            return None

    while True:
        phone = input("Enter phone: ").strip()
        if validate_phone(phone):
            break
        print("Invalid phone number.")
        if input("Try again? (y/n): ").lower() != "y":
            return None

    while True:
        password = input("Enter password: ").strip()
        if validate_password(password):
            break
        print("Weak password.")
        if input("Try again? (y/n): ").lower() != "y":
            return None

    return {
        "email": email,
        "phone": phone,
        "password": password
    }


def run_examples():
    print("\nRunning Test Cases...\n")

    email = "john.doe@gmail.com"
    phone = "07234567"
    password = "SecurePass123"

    print(f"Email    : {email} -> {'Valid' if validate_email(email) else 'Invalid'}")
    print(f"Phone    : {phone} -> {'Valid' if validate_phone(phone) else 'Invalid'}")
    print(f"Password : {password} -> {'Valid' if validate_password(password) else 'Invalid'}")


def test_validators():
    print("\nTesting Validators...\n")

    emails = ["john@gmail.com", "john@com", "@gmail.com"]
    for e in emails:
        print(f"{e:20} -> {'Valid' if validate_email(e) else 'Invalid'}")

    phones = ["0712345678", "0112345678", "07123"]
    for p in phones:
        print(f"{p:15} -> {'Valid' if validate_phone(p) else 'Invalid'}")

    passwords = ["password123", "12345678", "short"]
    for p in passwords:
        print(f"{p:15} -> {'Valid' if validate_password(p) else 'Invalid'}")


def run_registration():
    display_rules()
    user = get_user_data()

    if user:
        print("\nRegistration Successful")
        print(f"Email : {user['email']}")
        print(f"Phone : {user['phone']}")
        print(f"Password : {'*' * len(user['password'])}")
    else:
        print("\nRegistration Cancelled")


def validate_email_feedback(email):
    if not email:
        return False, "Email cannot be empty"
    if '@' not in email:
        return False, "Missing @"
    if email.count('@') > 1:
        return False, "Too many @ symbols"

    local, domain = email.split('@')
    if not local:
        return False, "Missing username"
    if '.' not in domain:
        return False, "Missing domain extension"

    return True, "Valid email"


def validate_phone_feedback(phone):
    cleaned = phone.replace(" ", "").replace("-", "")

    if not cleaned:
        return False, "Empty phone"
    if not cleaned.startswith("07"):
        return False, "Must start with 07"
    if len(cleaned) != 10:
        return False, "Must be 10 digits"
    if not cleaned.isdigit():
        return False, "Numbers only"

    return True, "Valid phone"


def validate_password_feedback(password):
    if len(password) < 8:
        return False, "Too short"
    if not any(c.isalpha() for c in password):
        return False, "Needs a letter"
    if not any(c.isdigit() for c in password):
        return False, "Needs a number"

    return True, "Strong password"


if __name__ == "__main__":
    print("\nUSER REGISTRATION SYSTEM")

    while True:
        print("\nMenu:")
        print("1. Run test cases")
        print("2. Register user")
        print("3. Test validators")
        print("4. Show rules")
        print("5. Exit")

        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            run_examples()
            input("\nPress Enter to continue...")

        elif choice == "2":
            run_registration()
            input("\nPress Enter to continue...")

        elif choice == "3":
            test_validators()
            input("\nPress Enter to continue...")

        elif choice == "4":
            display_rules()
            input("\nPress Enter to continue...")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")