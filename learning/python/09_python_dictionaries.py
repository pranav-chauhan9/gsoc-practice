# Python Dictionaries

student = {
    "name": "Pranav",
    "course": "B.Tech CSE",
    "year": 3,
    "university": "Amity University",
}

# Access values
print("--- Student Information ---")
print("Name:", student["name"])
print("Course:", student["course"])
print("Year:", student["year"])

# Add a new key
student["language"] = "Python"

# Update a value
student["year"] = 4

print("\n--- Updated Dictionary ---")
print(student)

# Dictionary methods
print("\n--- Dictionary Methods ---")
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())

# Loop through dictionary
print("\n--- Loop Through Dictionary ---")

for key, value in student.items():
    print(key, ":", value)

# Safely access a missing key
print("\nGitHub:", student.get("github", "Not provided"))
