def check_password_strength(password):
    """
    Evaluates password strength based on criteria.
    Returns a score (0-5) and feedback.
    """
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Password should include at least one uppercase letter.")

    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("Password should include at least one lowercase letter.")

    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Password should include at least one digit.")

    if any(char in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~" for char in password):
        score += 1
    else:
        feedback.append("Password should include at least one special character.")
    
    strength = ["Very Weak", "Weak", "Fair", "Good", "Strong", "Very Strong"]
    return strength, feedback

def main():
    password = input("Enter a password to check: ").strip()
    if not password:
        print("Password cannot be empty.")
        return
    
    strength, feedback = check_password_strength(password)
    print(f"Password Strength: {strength}")
    if feedback:
        print("Suggestions:")
        for item in feedback:
            print(f"- {item}")
    else:
        print("Great! Your password is very strong.")

if __name__ == "__main__":
    main()        




    