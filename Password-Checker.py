
import re
import getpass
import string

def check_password(password):

    score = 0
    feedback = []

    # 1. Password length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters")

    if len(password) >= 12:
        score += 1
    else:
        feedback.append("Use 12 or more characters")

    # 2. Uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters (A-Z)")

    # 3. Lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters (a-z)")

    # 4. Numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add numbers (0-9)")

    # 5. Special characters
    if re.search(r"[^a-zA-Z0-9]", password):
        score += 1
    else:
        feedback.append("Add special characters (!@#$%)")

    # 6. Common password patterns
    common = ["password", "123456", "qwerty",
              "admin", "letmein"]

    if password.lower() in common:
        score = 0
        feedback.append("This is a common password!")

    # 7. Repeated characters
    if re.search(r"(.)\1{3,}", password):
        score -= 1
        feedback.append("Avoid repeated characters")

    score = max(0, score)

    # Strength classification
    if score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    return score, strength, feedback


def main():

    print("=" * 45)
    print("       PASSWORD STRENGTH CHECKER")
    print("=" * 45)

    password = getpass.getpass(
        "Enter your password: "
    )

    score, strength, feedback = check_password(password)

    print("\nPassword Analysis")
    print("-" * 45)

    print(f"Strength : {strength}")
    print(f"Score    : {score}/6")

    if strength == "STRONG":
        print("Excellent! Your password meets the checks.")

    else:
        print("\nSuggestions:")
        for item in feedback:
            print("-", item)

    print("\n" + "=" * 45)


if __name__ == "__main__":
    main()

