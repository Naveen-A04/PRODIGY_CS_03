def check_pass(password):
    if password is None or password == "":
        print("No password provided.")
        return

    spec = "!#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"

    if len(password) < 8:
        print("Password must be at least 8 characters long.")
        return

    has_digit = any(char.isdigit() for char in password)
    has_lower = any(char.islower() for char in password)
    has_upper = any(char.isupper() for char in password)
    has_special = any(char in spec for char in password)

    if has_digit and has_lower and has_upper and has_special:
        print("Password complexity: STRONG")
        print("Feedback: Your password is strong.")

    elif has_digit and has_lower or has_upper:
        print("Password complexity: MEDIUM")
        print("Feedback: Consider adding special characters to enhance security.")

    else:
        print("Password complexity: WEAK")
        print("Feedback: Use uppercase, lowercase, digits, and special characters.")

password = input("Enter your password: ")
check_pass(password)

