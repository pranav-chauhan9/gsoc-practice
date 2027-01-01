# Python Loops

# 1. For Loop
print("--- For Loop ---")

for i in range(1, 11):
    print(i)


# 2. While Loop
print("\n--- While Loop ---")

count = 1

while count <= 5:
    print(count)
    count += 1


# 3. Multiplication Table
print("\n--- Multiplication Table ---")

number = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")


# 4. Break Statement
print("\n--- Break Example ---")

for i in range(1, 10):
    if i == 5:
        break
    print(i)


# 5. Continue Statement
print("\n--- Continue Example ---")

for i in range(1, 6):
    if i == 3:
        continue
    print(i)
