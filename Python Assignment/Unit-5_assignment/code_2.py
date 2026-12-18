# Program 5.2 Multi-Chart Student Performance Report
# Topics: Pandas + Matplotlib: Bar, Pie & Histogram Charts.
# Program:

# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create student dataset (20 students, 5 subjects)
data = {
    "Name": ["Rahul", "Amit", "Priya", "Neha", "Ravi",
             "Pooja", "Karan", "Simran", "Arjun", "Anjali",
             "Vikas", "Sneha", "Rohit", "Kavya", "Manish",
             "Riya", "Aman", "Sonia", "Varun", "Nisha"],

    "English": [85, 70, 90, 60, 75, 95, 55, 80, 65, 88,
                72, 92, 68, 78, 82, 94, 58, 86, 74, 89],

    "Maths": [90, 65, 95, 55, 80, 88, 60, 85, 70, 92,
              75, 96, 62, 82, 87, 91, 59, 89, 77, 93],

    "Science": [88, 75, 92, 65, 78, 90, 58, 82, 68, 85,
                73, 94, 64, 80, 86, 95, 57, 87, 76, 91],

    "Computer": [95, 80, 98, 70, 85, 92, 65, 88, 75, 94,
                 78, 97, 69, 84, 90, 96, 63, 91, 81, 93],

    "History": [80, 68, 85, 58, 72, 88, 52, 78, 62, 82,
                70, 90, 60, 75, 79, 89, 55, 83, 71, 86]
}

df = pd.DataFrame(data)

# Step 2: Calculate total and percentage
subjects = ["English", "Maths", "Science", "Computer", "History"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

# Step 3: Assign grades
def calculate_grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 50:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("Student Performance Report:")
print(df)

# Step 4: Calculate subject averages
averages = df[subjects].mean()

print("\nSubject Averages:")
print(averages)

# Step 5: Create Bar Chart
plt.figure(figsize=(8, 5))

bars = plt.bar(subjects, averages)

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y")

# Display values on bars
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2,
             bar.get_height(),
             round(bar.get_height(), 2),
             ha="center", va="bottom")

plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# Step 6: Create Pie Chart
grade_counts = df["Grade"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=[0.1] + [0] * (len(grade_counts) - 1),
    startangle=90
)

plt.title("Grade Distribution")
plt.legend(title="Grades")
plt.tight_layout()
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# Step 7: Create Histogram
plt.figure(figsize=(8, 5))

plt.hist(df["Percentage"], bins=6, edgecolor="black")

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y")

plt.tight_layout()
plt.savefig("histogram.png", dpi=300)
plt.show()

# Step 8: Save report
df.to_csv("student_report.csv", index=False)

print("\nAll charts and report saved successfully!")


# Sample Output:

# Student Performance Report:
#      Name  Total  Percentage Grade
# 0   Rahul    438       87.6     B
# 1    Amit    358       71.6     C
# 2   Priya    460       92.0     A
# ...

# Subject Averages:
# English     ...
# Maths       ...
# Science     ...
# Computer    ...
# History     ...

# All charts and report saved successfully!