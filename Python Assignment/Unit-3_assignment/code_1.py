# Program 3.1 Multi-Account Banking Application
# Topics: Classes, Constructors, Encapsulation and Class Variables.

# Program:
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 5

    def __init__(self, acc_no, balance):
        self.acc_no = acc_no
        self.__balance = balance
        self.history = []
        self.overdraft_limit = 5000

        BankAccount.total_accounts += 1

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposit: " + str(amount))
            print("Money deposited successfully")
        else:
            print("Invalid amount")

    # Withdraw money with overdraft protection
    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance + self.overdraft_limit:
            self.__balance -= amount
            self.history.append("Withdraw: " + str(amount))
            print("Money withdrawn successfully")
        else:
            print("Overdraft limit exceeded")

    # Transfer money
    def transfer(self, other, amount):
        if amount > 0 and amount <= self.__balance + self.overdraft_limit:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred: " + str(amount))
            other.history.append("Received: " + str(amount))
            print("Transfer successful")
        else:
            print("Transfer failed")

    # Display balance
    def show_balance(self):
        print("Account Number:", self.acc_no)
        print("Balance:", self.__balance)

    # Class method
    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate
        print("Interest rate updated:", rate)

    # Static method
    @staticmethod
    def validate_account(acc_no):
        return acc_no.isdigit() and len(acc_no) >= 4


# Main program
accounts = {}

while True:
    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Update Interest")
    print("7. Total Accounts")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        acc = input("Enter account number: ")

        if BankAccount.validate_account(acc) and acc not in accounts:
            balance = float(input("Enter opening balance: "))
            if balance >= 0:
                accounts[acc] = BankAccount(acc, balance)
                print("Account created")
            else:
                print("Invalid balance")
        else:
            print("Invalid or duplicate account number")

    elif choice == "2":
        acc = input("Enter account number: ")
        if acc in accounts:
            amount = float(input("Enter amount: "))
            accounts[acc].deposit(amount)
        else:
            print("Account not found")

    elif choice == "3":
        acc = input("Enter account number: ")
        if acc in accounts:
            amount = float(input("Enter amount: "))
            accounts[acc].withdraw(amount)
        else:
            print("Account not found")

    elif choice == "4":
        a1 = input("Enter sender account: ")
        a2 = input("Enter receiver account: ")

        if a1 in accounts and a2 in accounts and a1 != a2:
            amount = float(input("Enter amount: "))
            accounts[a1].transfer(accounts[a2], amount)
        else:
            print("Invalid accounts")

    elif choice == "5":
        acc = input("Enter account number: ")
        if acc in accounts:
            accounts[acc].show_balance()
        else:
            print("Account not found")

    elif choice == "6":
        rate = float(input("Enter new interest rate: "))
        if rate >= 0:
            BankAccount.update_interest(rate)
        else:
            print("Invalid rate")

    elif choice == "7":
        print("Total Accounts:", BankAccount.total_accounts)

    elif choice == "8":
        print("Thank you!")
        break

    else:
        print("Invalid choice")

# Sample Output

# 1. Create Account
# 2. Deposit
# 3. Withdraw
# 4. Transfer
# 5. Check Balance
# 6. Update Interest
# 7. Total Accounts
# 8. Exit

# Enter choice: 1
# Enter account number: 1234
# Enter opening balance: 10000
# Account created

# Enter choice: 2
# Enter account number: 1234
# Enter amount: 2000
# Money deposited successfully

# Enter choice: 5
# Enter account number: 1234
# Account Number: 1234
# Balance: 12000