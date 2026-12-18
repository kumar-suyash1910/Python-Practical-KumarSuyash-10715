# Program 3.2 University Employee & Payroll System
# Topics: Inheritance, Method Overriding & Polymorphism
# Program:

# University Employee & Payroll System

# Base class
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)


# Full Time Employee
class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department,
                 base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


# Part Time Employee
class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours


# Intern Employee
class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100


# Creating employee objects
e1 = FullTimeEmployee(101, "Rahul", "IT", 30000, 5000, 3000, 2000)

e2 = PartTimeEmployee(102, "Amit", "HR", 200, 80)

e3 = Intern(103, "Priya", "Finance", 10000, 90)

# Store employees in a list
employees = [e1, e2, e3]

total = 0

# Generate payroll report
print("\nUNIVERSITY PAYROLL REPORT")

for emp in employees:
    emp.display_info()

    salary = emp.calculate_salary()

    print("Monthly Salary:", salary)
    print("----------------------")

    total = total + salary

print("Total Monthly Expenditure:", total)

# Sample Output:
# UNIVERSITY PAYROLL REPORT

# Employee ID: 101
# Name: Rahul
# Department: IT
# Monthly Salary: 40000
# ----------------------

# Employee ID: 102
# Name: Amit
# Department: HR
# Monthly Salary: 16000
# ----------------------

# Employee ID: 103
# Name: Priya
# Department: Finance
# Monthly Salary: 9000.0
# ----------------------

# Total Monthly Expenditure: 65000.0