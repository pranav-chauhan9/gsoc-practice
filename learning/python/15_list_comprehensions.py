# Python List Comprehensions

print("--- Normal List Creation ---")

numbers = []

for number in range(1, 6):
    numbers.append(number)

print("Numbers:", numbers)


print("\n--- List Comprehension ---")

squares = [number ** 2 for number in range(1, 6)]

print("Squares:", squares)


print("\n--- Even Numbers ---")

even_numbers = [
    number for number in range(1, 11)
    if number % 2 == 0
]

print("Even numbers:", even_numbers)


print("\n--- Conditional List Comprehension ---")

results = [
    "Even" if number % 2 == 0 else "Odd"
    for number in range(1, 6)
]

print("Results:", results)