# ==============================
# Codesaga Day 17 Practice
# Logical Operators
# ==============================

# ------------------------------
# AND Operator
# ------------------------------
num = 12

if num > 10 and num < 20:
    print("Valid")
else:
    print("Invalid")


# ------------------------------
# OR Operator
# ------------------------------
num = -5

if num < 0 or num > 100:
    print("Out of Range")
else:
    print("Normal")


# ------------------------------
# NOT Operator
# ------------------------------
num = 7

if not (num < 5):
    print("Greater or Equal to 5")
else:
    print("Smaller")


# ------------------------------
# Multiple Conditions
# ------------------------------
num = 42

if num >= 1 and num <= 100 and num % 2 == 0 and num % 5 != 0:
    print("Pass")
else:
    print("Fail")


# ------------------------------
# Mixed Logical Operators
# ------------------------------
num = -3

if (num > 10 or num < 0) and num % 2 != 0:
    print("Valid")
else:
    print("Invalid")


# ------------------------------
# Range + Divisible Check
# ------------------------------
num = 75

if not (num < 50) and not (num > 100) and num % 4 == 0:
    print("In Range")
else:
    print("Out")


# ------------------------------
# Combined Logic
# ------------------------------
num = 30

if (num % 2 == 0 and num % 3 == 0) or (num % 5 == 0 and num % 10 != 0):
    print("Special")
else:
    print("Normal")


# ------------------------------
# Debug Practice
# ------------------------------
num = 20

if (num > 10 or num < 0) and num % 5 != 0:
    print("A")
else:
    print("B")


# ------------------------------
# Nested Logic Thinking
# ------------------------------
num = 7

if num > 5 or num < 3:
    if num > 10 and num < 20:
        print("A")
    else:
        print("B")
else:
    print("C")