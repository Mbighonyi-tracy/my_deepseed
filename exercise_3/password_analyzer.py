# import re


COMMON_PASSWORDS = [
    "password", "123456", "123456789", "qwerty", "abc123", "football",  "letmein",
    "dragon", "111111", "baseball", "iloveyou", "master", "sunshine", "ashley", "bailey",
    "passw0rd", "shadow", "123123", "654321", "superman", "qazwsx", "michael"
]

SPECIAL_CHARS = "!@#$%^&*"

def analyze_password(password):
    score = 0
    results = []
    suggestions = []

    # Length
    if len(password) >= 8:
        score += 20
        results.append(".  Length requirement (8+ chars)")
    else:
        results.append(".  Length requirement (8+ chars)")
        suggestions.append("- Use at least 8 characters")

    # Uppercase
    if any(c.isupper() for c in password):
        score += 20
        results.append(".  Contains uppercase letters")
    else:
        results.append(".  Contains uppercase letters")
        suggestions.append("- Add uppercase letters")

    # Lowercase
    if any(c.islower() for c in password):
        score += 20
        results.append(".  Contains lowercase letters")
    else:
        results.append(". Contains lowercase letters")
        suggestions.append("- Add lowercase letters")

    # Numbers
    if any(c.isdigit() for c in password):
        score += 20
        results.append(". Contains numbers")
    else:
        results.append(". Contains numbers")
        suggestions.append("- Add numbers")

    # Special characters
    if any(c in SPECIAL_CHARS for c in password):
        score += 20
        results.append(". Contains special characters")
    else:
        
        results.append(" . Contains special characters")
        suggestions.append(f"- Add special characters ({SPECIAL_CHARS})")

    # Not a common password
    if password.lower() not in COMMON_PASSWORDS:
        score += 20
        results.append("\n \n\nNot a common password")
    else:
        results.append("\n Common password detected")
        suggestions.append("- Avoid common password patterns")
        suggestions.append("- Consider using a passphrase instead")

    # Strength level
    if score <= 40:
        level = "Weak"
    elif score <= 60:
        level = "Fair"
    elif score <= 80:
        level = "Good"
    elif score <= 100:
        level = "Strong"
    else:
        level = "Excellent"

    return score, level, results, suggestions

def main():
    print("=== PASSWORD SECURITY ANALYZER ===")
    password = input("Enter password to analyze: ")

    print("\n🔒 SECURITY ANALYSIS RESULTS")
    print(f"Password: {password}")

    score, level, results, suggestions = analyze_password(password)
    print(f"Score: {score}/120 ({level})\n")

    for r in results:
        print(r)
    if suggestions:
        print("\n💡 SUGGESTIONS:")
        for s in suggestions:
            print(s)

if __name__ == "__main__":
    main()
