# Student Data Analysis Project

import numpy as np
import pandas as pd

# 1. Create student dataset
data = {
    "Name": ["Aman", "Riya", "Rahul", "Priya", "Karan"],
    "Python": [85, 92, 78, 95, 70],
    "Java": [80, 88, 75, 90, 72],
    "DBMS": [82, 94, 80, 92, 68],
}

df = pd.DataFrame(data)

print("===== STUDENT DATA ANALYSIS =====")

# 2. Calculate total marks
df["Total"] = df[["Python", "Java", "DBMS"]].sum(axis=1)

# 3. Calculate average marks
df["Average"] = df[["Python", "Java", "DBMS"]].mean(axis=1)


# 4. Assign grades
def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    else:
        return "D"


df["Grade"] = df["Average"].apply(calculate_grade)

# 5. Display complete report
print("\n--- Student Report ---")
print(df.to_string(index=False))

# 6. Find class statistics
print("\n--- Class Statistics ---")
print("Class Average:", np.mean(df["Average"]))
print("Highest Average:", np.max(df["Average"]))
print("Lowest Average:", np.min(df["Average"]))

# 7. Find top-performing student
top_student = df.loc[df["Average"].idxmax()]

print("\n--- Top Student ---")
print("Name:", top_student["Name"])
print("Average:", top_student["Average"])
print("Grade:", top_student["Grade"])

# 8. Save report
df.to_csv("student_analysis_report.csv", index=False)

print("\nReport saved successfully!")
