import re

print("=" * 45)
print("      Password Complexity Checker")
print("=" * 45)

password = input("Enter Password: ")

strength = 0

if len(password) >= 8:
    strength += 1

if re.search(r"[A-Z]", password):
    strength += 1

if re.search(r"[a-z]", password):
    strength += 1

if re.search(r"\d", password):
    strength += 1

if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    strength += 1

print("\nPassword Analysis")

if strength == 5:
    print("Strength : Very Strong")
elif strength == 4:
    print("Strength : Strong")
elif strength == 3:
    print("Strength : Medium")
elif strength == 2:
    print("Strength : Weak")
else:
    print("Strength : Very Weak")
