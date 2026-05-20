password = input("Enter your password: ")

score = 0

# Length check
if len(password) >= 8:
    score += 1

# Uppercase check
if any(char.isupper() for char in password):
    score += 1

# Lowercase check
if any(char.islower() for char in password):
    score += 1

# Number check
if any(char.isdigit() for char in password):
    score += 1

# Symbol check
if any(char in "!@#$%" for char in password):
    score += 1

# Result
if score <= 2:
    print("Weak ❌")
elif score <= 4:
    print("Medium ⚠️")
else:
    print("Strong ✅")
