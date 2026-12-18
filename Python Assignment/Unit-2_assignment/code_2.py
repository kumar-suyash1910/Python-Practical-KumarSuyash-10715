# Program 2.3 – Fault-Tolerant Scientific Calculator & Logger
# Topics: Functions, Math Module, Exception Handling, Try-Except-Else-Finally.

# Program:

# Custom Exception
class NegativeSqrtError(Exception):
    pass


# Store calculation history
history = []


def calculator():
    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")

    status = "FAILED"

    try:
        choice = int(input("Enter choice: "))

        if choice in [1, 2, 3, 4, 5]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                result = a + b

            elif choice == 2:
                result = a - b

            elif choice == 3:
                result = a * b

            elif choice == 4:
                result = a / b

            elif choice == 5:
                result = a ** b

        elif choice == 6:
            a = float(input("Enter number: "))

            if a < 0:
                raise NegativeSqrtError(
                    "Square root of negative number is not allowed"
                )

            result = math.sqrt(a)

        elif choice == 7:
            a = float(input("Enter number: "))
            result = math.log(a)

        elif choice == 8:
            a = float(input("Enter angle in degrees: "))
            result = math.sin(math.radians(a))

        elif choice == 9:
            a = float(input("Enter angle in degrees: "))
            result = math.cos(math.radians(a))

        elif choice == 10:
            a = float(input("Enter angle in degrees: "))

            if a % 180 == 90:
                raise ValueError("Tangent is undefined")

            result = math.tan(math.radians(a))

        else:
            raise ValueError("Invalid menu choice")

    except ValueError as e:
        print("Value Error:", e)

    except ZeroDivisionError:
        print("Error: Cannot divide by zero")

    except OverflowError:
        print("Error: Number is too large")

    except NegativeSqrtError as e:
        print("Custom Error:", e)

    else:
        print("Calculation Result:", result)
        history.append((choice, result))
        status = "SUCCESS"

    finally:
        print("Audit Status:", status)
        print("Calculation completed.")


# Main Menu
while True:
    calculator()

    print("\n===== OPTIONS =====")
    print("1. Continue")
    print("2. View History")
    print("0. Exit")

    option = input("Enter option: ")

    if option == "1":
        continue

    elif option == "2":
        print("\n===== VALID CALCULATION HISTORY =====")

        if len(history) == 0:
            print("No valid calculations.")
        else:
            for item in history:
                print(item)

    elif option == "0":
        print("Calculator Closed.")
        break

    else:
        print("Invalid option.")

# Sample Output:

# ===== SCIENTIFIC CALCULATOR =====
# 1. Addition
# 2. Subtraction
# 3. Multiplication
# 4. Division
# 5. Power
# 6. Square Root
# 7. Logarithm
# 8. Sine
# 9. Cosine
# 10. Tangent

# Enter choice: 1
# Enter first number: 20
# Enter second number: 10

# Calculation Result: 30.0
# Audit Status: SUCCESS
# Calculation completed.

# ===== OPTIONS =====
# 1. Continue
# 2. View History
# 0. Exit

# Enter option: 2

# ===== VALID CALCULATION HISTORY =====
# (1, 30.0)