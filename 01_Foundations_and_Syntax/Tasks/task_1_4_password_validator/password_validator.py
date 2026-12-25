# Task 1.4: Password Strength Validator

print("How strong is your password?")
print("You need 5 points to pass.")

score = 0

# Repeat until the password gets all 5 points
while score < 5:
    user_pass = input("\nPassword: ")
    score = 0
    digit_found = False
    symbol_found = False

    # Look for a digit and a symbol
    for letter in user_pass:
        if letter in "0123456789":
            digit_found = True
        if letter in "!@#$%^&":
            symbol_found = True

    # Every rule gives one point
    if len(user_pass) >= 8:
        score = score + 1
    else:
        print("Too short, use 8 characters or more.")

    # If lower() changes the text, it had an uppercase letter
    if user_pass != user_pass.lower():
        score = score + 1
    else:
        print("No uppercase letter.")

    # If upper() changes the text, it had a lowercase letter
    if user_pass != user_pass.upper():
        score = score + 1
    else:
        print("No lowercase letter.")

    if digit_found:
        score = score + 1
    else:
        print("No digit.")

    if symbol_found:
        score = score + 1
    else:
        print("No symbol, use one of these: !@#$%^&")

    print(f"Score: {score} out of 5")

print("Password accepted!")