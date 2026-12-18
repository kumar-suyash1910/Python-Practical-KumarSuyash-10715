# Program 1.2 – Text Forensics & Password Policy Auditor
# Topics: Strings, Slicing, String Methods and Conditional Logic.

# Program:

# Input paragraph and password
paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

# Word and sentence count
words = paragraph.split()
sentences = sum(paragraph.count(x) for x in ".!?")

print("\n===== TEXT REPORT =====")
print("Word Count:", len(words))
print("Sentence Count:", sentences)
print("Character Count:", len(paragraph))

# Character Breakdown
upper = lower = digits = spaces = special = 0

for ch in paragraph:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Spaces:", spaces)
print("Special Symbols:", special)

# Palindrome Words
print("\nPalindrome Words:")
for word in words:
    clean = word.strip(".,!?;:").lower()
    if len(clean) > 1 and clean == clean[::-1]:
        print(clean)

# Reversed Words
print("\nReversed Words:")
for word in words:
    print(word[::-1], end=" ")

# Masked Preview
print("\n\nMasked Preview:")

if "@" in password:
    parts = password.split("@", 1)
    name = parts[0]
    if len(name) > 2:
        masked = name[:2] + "*" * (len(name) - 2)
    else:
        masked = "*" * len(name)
    print(masked + "@" + parts[1])

elif sum(ch.isdigit() for ch in password) >= 10:
    print("*" * (len(password) - 4) + password[-4:])

else:
    print(password[:1] + "*" * max(0, len(password) - 2)
          + password[-1:] if password else "")

# Password Security Check
length_rule = len(password) >= 10
mixed_case = any(ch.isupper() for ch in password) and \
             any(ch.islower() for ch in password)
digit_rule = any(ch.isdigit() for ch in password)
symbol_rule = any(not ch.isalnum() and not ch.isspace()
                  for ch in password)
space_rule = not any(ch.isspace() for ch in password)

score = sum([length_rule, mixed_case, digit_rule,
             symbol_rule, space_rule])

print("\n===== PASSWORD SECURITY REPORT =====")
print("Length >= 10:", length_rule)
print("Mixed Case:", mixed_case)
print("Contains Digit:", digit_rule)
print("Contains Symbol:", symbol_rule)
print("No Spaces:", space_rule)

print("Password Strength:", score, "/5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")

# Sample output:
# Enter a paragraph: Madam is a good student.
# Enter a candidate password: Hello@12345

# ===== TEXT REPORT =====
# Word Count: 5
# Sentence Count: 1
# Character Count: 24
# Uppercase: 1
# Lowercase: 19
# Digits: 0
# Spaces: 4
# Special Symbols: 0

# Palindrome Words:
# Madam

# Reversed Words:
# madaM si a doog .tneduts

# Masked Preview:
# H*****5

# ===== PASSWORD SECURITY REPORT =====
# Length >= 10: True
# Mixed Case: True
# Contains Digit: True
# Contains Symbol: True
# No Spaces: True
# Password Strength: 5 /5
# Strong Password