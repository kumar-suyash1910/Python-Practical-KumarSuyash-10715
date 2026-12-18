# Program 4.2 Structured Data ETL Pipeline (CSV → JSON & XML)
# Topics: CSV, JSON, XML & HTML File Handling.
# Program:

# Structured Data ETL Pipeline

import csv
import json
import xml.etree.ElementTree as ET
import statistics

# Step 1: Create CSV file
records = [
    [1, "Rahul", "IT", 85, "Pass"],
    [2, "Amit", "HR", 65, "Fail"],
    [3, "Priya", "IT", 90, "Pass"],
    [4, "Ravi", "Finance", 75, "Pass"],
    [5, "Neha", "HR", 80, "Pass"],
    [6, "Ankit", "IT", 55, "Fail"],
    [7, "Pooja", "Finance", 95, "Pass"],
    [8, "Karan", "HR", 70, "Pass"],
    [9, "Simran", "IT", 88, "Pass"],
    [10, "Arjun", "Finance", 60, "Fail"]
]

fields = ["ID", "Name", "Category", "Score", "Status"]

try:
    # Write CSV file
    with open("students.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(fields)
        writer.writerows(records)

    # Read CSV file
    with open("students.csv", "r") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    # Convert score into integer
    for row in data:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])

    # Calculate statistics
    scores = [row["Score"] for row in data]

    print("Total Records:", len(data))
    print("Mean:", statistics.mean(scores))
    print("Minimum:", min(scores))
    print("Maximum:", max(scores))

    # Group statistics
    groups = {}

    for row in data:
        category = row["Category"]

        if category not in groups:
            groups[category] = []

        groups[category].append(row["Score"])

    print("\nCategory Statistics:")

    for category, values in groups.items():
        print(category)
        print("Mean:", statistics.mean(values))
        print("Minimum:", min(values))
        print("Maximum:", max(values))
        print("Count:", len(values))

    # Filter records with score >= 70
    filtered = [row for row in data if row["Score"] >= 70]

    print("\nFiltered Records:", len(filtered))

    # Export JSON file
    with open("students.json", "w") as file:
        json.dump(filtered, file, indent=4)

    # Export XML file
    root = ET.Element("Students")

    for row in filtered:
        student = ET.SubElement(root, "Student")

        for key, value in row.items():
            ET.SubElement(student, key).text = str(value)

    tree = ET.ElementTree(root)
    tree.write("students.xml", encoding="unicode",
               xml_declaration=True)

    # Export HTML file
    with open("students.html", "w") as file:
        file.write("<html><head><title>Student Report</title>")
        file.write("<style>table {border-collapse: collapse;}")
        file.write("td,th {border:1px solid black;padding:8px;}")
        file.write("</style></head><body>")
        file.write("<h2>Student Report</h2><table>")

        file.write("<tr>")
        for field in fields:
            file.write("<th>" + field + "</th>")
        file.write("</tr>")

        for row in filtered:
            file.write("<tr>")
            for field in fields:
                file.write("<td>" + str(row[field]) + "</td>")
            file.write("</tr>")

        file.write("</table></body></html>")

    print("\nFiles created successfully!")
    print("students.csv")
    print("students.json")
    print("students.xml")
    print("students.html")

except Exception as e:
    print("Error:", e)

#Sample Output:

# Total Records: 10
# Mean: 76.3
# Minimum: 55
# Maximum: 95

# Category Statistics:

# IT
# Mean: 79.5
# Minimum: 55
# Maximum: 90
# Count: 4

# HR
# Mean: 71.67
# Minimum: 65
# Maximum: 80
# Count: 3

# Finance
# Mean: 76.67
# Minimum: 60
# Maximum: 95
# Count: 3

# Filtered Records: 7

# Files created successfully!
# students.csv
# students.json
# students.xml
# students.html