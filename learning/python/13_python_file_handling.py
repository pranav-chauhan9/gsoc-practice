# Python File Handling

# 1. Write to a file
print("--- Writing File ---")

with open("student.txt", "w") as file:
    file.write("Name: Pranav\n")
    file.write("Course: B.Tech CSE\n")
    file.write("Language: Python\n")

print("File created successfully.")


# 2. Read from a file
print("\n--- Reading File ---")

with open("student.txt", "r") as file:
    content = file.read()
    print(content)


# 3. Append to a file
print("--- Appending File ---")

with open("student.txt", "a") as file:
    file.write("Learning: Open Source Development\n")

print("New information added.")


# 4. Read updated content
print("\n--- Updated File ---")

with open("student.txt", "r") as file:
    print(file.read())


# 5. Read line by line
print("--- Reading Line by Line ---")

with open("student.txt", "r") as file:
    for line in file:
        print(line.strip())