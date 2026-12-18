# Program 1.1 – Menu-Driven Number Theory & Pattern Suite
# Topics: Data Types, Type Casting, Operators, Loops, If-Else, Continue, Pass and Break.

# Program:
while True:
    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        n = int(input("Enter a positive number: "))

        if n <= 0:
            print("Please enter a positive number.")
            continue

        # Prime Check
        prime = True
        if n <= 1:
            prime = False
        else:
            for i in range(2, n):
                if n % i == 0:
                    prime = False
                    break

        if prime:
            print(n, "is a Prime Number")
        else:
            print(n, "is not a Prime Number")

        # Prime Factors
        print("Prime Factors:")
        temp = n
        factor = 2

        while temp > 1:
            if temp % factor == 0:
                print(factor, end=" ")
                temp = temp // factor
            else:
                factor += 1
        print()

    elif choice == "2":
        n = int(input("Enter a number: "))

        # Armstrong Check
        temp = n
        digits = len(str(abs(n)))
        total = 0

        while temp > 0:
            digit = temp % 10
            total += digit ** digits
            temp //= 10

        if n >= 0 and total == n:
            print("Armstrong Number")
        else:
            print("Not an Armstrong Number")

        # Palindrome Check
        if str(n) == str(n)[::-1]:
            print("Palindrome Number")
        else:
            print("Not a Palindrome Number")

    elif choice == "3":
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        # GCD Calculation
        x, y = a, b

        while y != 0:
            x, y = y, x % y

        gcd = abs(x)

        # LCM Calculation
        if a == 0 or b == 0:
            lcm = 0
        else:
            lcm = abs(a * b) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == "4":
        rows = int(input("Enter number of rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == "5":
        pass

    elif choice == "0":
        print("Program Ended.")
        break

    else:
        print("Invalid Choice! Try Again.")
        continue

    # Sample Output:
# ===== NUMBER THEORY MENU =====
# 1. Prime Factors and Prime Check
# 2. Armstrong and Palindrome
# 3. GCD and LCM
# 4. Numeric Pyramid Pattern
# 5. Future Option
# 0. Exit

# Enter your choice: 1
# Enter a positive number: 12

# 12 is not a Prime Number
# Prime Factors:
# 2 2 3
