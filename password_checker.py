import string

def check_password(password):
    score = 0
    recommendations = []

    if len(password) >= 12:
       score += 1
        
        
    else:
     recommendations.append("Use at least 12 characters.")

    # Check uppercase letters
    if any(char.isupper() for char in password):
        score += 1
    else:
        recommendations.append("Add uppercase letters.")

    if any(char.islower() for char in password):
        score += 1
    else:
        recommendations.append("Add lowercase letters.")

    
    if any(char.isdigit() for char in password):
        score += 1
    else:
        recommendations.append("Add numbers.")  

    if any(char in string.punctuation for char in password):
        score += 1
    else:
        recommendations.append("Add special characters.")

    if any(char.isdigit() for char in password):
        score += 1
    else:
        recommendations.append("Add numbers.")

    if any(char in string.punctuation for char in password):
        score += 1
    else:
        recommendations.append("Add special characters.")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return score, strength, recommendations        

def main():
    print("=" * 40)
    print("     PASSWORD SECURITY CHECKER")
    print("=" * 40)

    password = input("Enter your password: ")

    score, strength, recommendations = check_password(password)

    print("\nPassword Analysis")
    print("-" * 40)
    print("Score:", score, "/ 5")
    print("Strength:", strength)

    if recommendations:
        print("\nRecommendations:")
        for recommendation in recommendations:
            print("- ", recommendation)
    else:
        print("\nYour password meets all five checks.")

    print("\n" + "=" * 40)


if __name__ == "__main__":
    main()