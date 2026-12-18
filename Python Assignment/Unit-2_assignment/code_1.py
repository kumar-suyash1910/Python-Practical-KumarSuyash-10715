# Program 2.2 – Functional Data Pipeline & Recursive Toolkit
# Topics: Functions, Scope, Lambda, Map, Filter and Recursion.

# Program:

operations = 0

# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Recursive Factorial
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Recursive List Sum
def list_sum(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + list_sum(numbers[1:])


# Recursive Binary Search
def binary_search(arr, key, low=0, high=None):
    if high is None:
        high = len(arr) - 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1)
    else:
        return binary_search(arr, key, mid + 1, high)


# Default and Keyword Arguments
def greet(name, message="Welcome"):
    print(message, name)


# Local and Global Scope
def count_operation():
    global operations
    operations += 1


# Menu Driven Program
while True:
    print("\n===== RECURSIVE TOOLKIT =====")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Data Transformation Pipeline")
    print("6. Default and Keyword Arguments")
    print("7. Show Total Operations")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        n = int(input("Enter number: "))
        if n < 0:
            print("Enter a non-negative number.")
            continue
        print("Fibonacci:", [fibonacci(i) for i in range(n)])
        count_operation()

    elif choice == "2":
        n = int(input("Enter number: "))
        if n < 0:
            print("Enter a non-negative number.")
            continue
        print("Factorial:", factorial(n))
        count_operation()

    elif choice == "3":
        numbers = list(map(int, input("Enter numbers: ").split()))
        print("List Sum:", list_sum(numbers))
        count_operation()

    elif choice == "4":
        arr = sorted(list(map(int, input("Enter sorted numbers: ").split())))
        key = int(input("Enter search value: "))

        result = binary_search(arr, key)

        if result == -1:
            print("Element not found")
        else:
            print("Element found at index:", result)

        count_operation()

    elif choice == "5":
        numbers = list(map(int, input("Enter numbers: ").split()))

        # Remove negative numbers
        clean = list(filter(lambda x: x >= 0, numbers))

        # Extract even numbers
        even = list(filter(lambda x: x % 2 == 0, clean))

        # Square even numbers
        squared = list(map(lambda x: x ** 2, even))

        # Apply 10% discount
        discounted = list(map(lambda x: x * 0.90, squared))

        print("Clean Numbers:", clean)
        print("Even Numbers:", even)
        print("Squared Values:", squared)
        print("Discounted Values:", discounted)

        count_operation()

    elif choice == "6":
        name = input("Enter name: ")
        greet(name)
        greet(name, message="Hello")
        greet(message="Good Morning", name=name)
        count_operation()

    elif choice == "7":
        print("Total Operations Executed:", operations)

    elif choice == "0":
        print("Program Ended.")
        break

    else:
        print("Invalid Choice.")

# Sample Output:
# ===== RECURSIVE TOOLKIT =====

# Enter choice: 1
# Enter number: 7
# Fibonacci: [0, 1, 1, 2, 3, 5, 8]

# Enter choice: 2
# Enter number: 5
# Factorial: 120

# Enter choice: 3
# Enter numbers: 10 20 30
# List Sum: 60

# Enter choice: 4
# Enter sorted numbers: 10 20 30 40 50
# Enter search value: 30
# Element found at index: 2

# Enter choice: 5
# Enter numbers: -2 4 5 6 8

# Clean Numbers: [4, 5, 6, 8]
# Even Numbers: [4, 6, 8]
# Squared Values: [16, 36, 64]
# Discounted Values: [14.4, 32.4, 57.6]

# Enter choice: 7
# Total Operations Executed: 5