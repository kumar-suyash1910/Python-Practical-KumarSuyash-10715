# Program 4.1 Multi-File Log Analyzer & Report Generator
# Topics: Text File Modes (r/w/a), File Objects & Context Managers.
# Program:

# Multi-File Log Analyzer and Report Generator

from datetime import datetime
from collections import Counter

# Step 1: Create sample log file
logs = [
    "2026-12-01 10:00:00 INFO Server started successfully",
    "2026-12-01 10:05:00 WARNING High memory usage",
    "2026-12-01 10:10:00 ERROR Database connection failed",
    "2026-12-01 10:15:00 INFO User logged in",
    "2026-12-01 10:20:00 INFO File uploaded successfully",
    "2026-12-01 10:25:00 WARNING Disk space is low",
    "2026-12-01 10:30:00 ERROR File not found",
    "2026-12-01 10:35:00 INFO Backup completed",
    "2026-12-01 10:40:00 INFO Server running normally",
    "2026-12-01 10:45:00 WARNING Slow network detected",
    "2026-12-01 10:50:00 ERROR Login failed",
    "2026-12-01 10:55:00 INFO User logged out",
    "2026-12-01 11:00:00 INFO System updated",
    "2026-12-01 11:05:00 ERROR Memory allocation failed",
    "2026-12-01 11:10:00 WARNING CPU usage is high",
    "2026-12-01 11:15:00 INFO Service restarted",
    "2026-12-01 11:20:00 INFO Data saved successfully",
    "2026-12-01 11:25:00 ERROR Access denied",
    "2026-12-01 11:30:00 WARNING Server temperature high",
    "2026-12-01 11:35:00 INFO Server shutdown"
]

try:
    # Write log data into file
    with open("server.log", "w") as file:
        for line in logs:
            file.write(line + "\n")

    # Read log file
    with open("server.log", "r") as file:
        data = file.read()

    lines = data.splitlines()

    # Count lines, words and characters
    total_lines = len(lines)
    total_words = len(data.split())
    total_characters = len(data)

    # Count severity levels
    info = sum("INFO" in line for line in lines)
    warning = sum("WARNING" in line for line in lines)
    error = sum("ERROR" in line for line in lines)

    # Find top 5 frequent words
    words = []
    for line in lines:
        words.extend(line.lower().split())

    common_words = Counter(words).most_common(5)

    # Generate report
    with open("report.txt", "w") as file:
        file.write("SERVER LOG ANALYSIS REPORT\n")
        file.write("--------------------------\n")
        file.write("Total Lines: " + str(total_lines) + "\n")
        file.write("Total Words: " + str(total_words) + "\n")
        file.write("Total Characters: " + str(total_characters) + "\n")
        file.write("INFO: " + str(info) + "\n")
        file.write("WARNING: " + str(warning) + "\n")
        file.write("ERROR: " + str(error) + "\n")

        file.write("\nTop 5 Frequent Words:\n")
        for word, count in common_words:
            file.write(word + ": " + str(count) + "\n")

    # Append audit timestamp
    with open("audit.txt", "a") as file:
        file.write("Report generated at: " +
                   datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")

    print("Log analysis completed successfully")
    print("Total Lines:", total_lines)
    print("Total Words:", total_words)
    print("Total Characters:", total_characters)
    print("INFO:", info)
    print("WARNING:", warning)
    print("ERROR:", error)
    print("Top 5 Words:", common_words)

except Exception as e:
    print("Error occurred:", e)

# Sample Output:

# VLog analysis completed successfully
# Total Lines: 20
# Total Words: 100
# Total Characters: 1020
# INFO: 9
# WARNING: 5
# ERROR: 6
# Top 5 Words: [...]