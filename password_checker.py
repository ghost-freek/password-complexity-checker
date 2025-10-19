import re

def check_password_strength(password):
    """Assess the strength of a password and return a rating with feedback."""
    # Initialize score and feedback
    score = 0
    feedback = []

    # Criteria 1: Length
    if len(password) < 8:
        feedback.append("❌ Password is too short. Use at least 8 characters.")
    elif len(password) < 12:
        feedback.append("⚠️ Password length is moderate. Consider using 12+ characters.")
        score += 1
    else:
        feedback.append("✅ Good password length.")
        score += 2

    # Criteria 2: Uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("❌ Add at least one uppercase letter.")

    # Criteria 3: Lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("❌ Add at least one lowercase letter.")

    # Criteria 4: Numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("❌ Add at least one number.")

    # Criteria 5: Special characters
    if re.search(r"[@$!%*?&^#_=+.,;:/\-]", password):
        score += 1
    else:
        feedback.append("❌ Add at least one special character (e.g., @, #, $, %).")

    # Determine strength level
    if score <= 2:
        strength = "Weak 🔴"
    elif 3 <= score <= 4:
        strength = "Moderate 🟡"
    else:
        strength = "Strong 🟢"

    return strength, feedback


# ---- Main Program ----
print("=== Password Strength Checker ===")
user_password = input("Enter your password to check: ")

strength, feedback = check_password_strength(user_password)
print("\nPassword Strength:", strength)
print("\nFeedback:")
for f in feedback:
