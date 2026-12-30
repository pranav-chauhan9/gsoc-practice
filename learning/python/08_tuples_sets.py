# Python Tuples and Sets

# 1. Tuples
print("--- Tuples ---")

languages = ("Python", "Java", "C++", "Python")

print("Original tuple:", languages)
print("First element:", languages[0])
print("Length:", len(languages))
print("Count of Python:", languages.count("Python"))
print("Index of Java:", languages.index("Java"))

# Tuple unpacking
a, b, c = (10, 20, 30)

print("Unpacked values:", a, b, c)


# 2. Sets
print("\n--- Sets ---")

numbers = {1, 2, 2, 3, 4, 4, 5}

print("Original set:", numbers)

numbers.add(6)
print("After adding:", numbers)

numbers.discard(3)
print("After removing:", numbers)


# 3. Set Operations
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print("\n--- Set Operations ---")
print("Union:", set_a | set_b)
print("Intersection:", set_a & set_b)
print("Difference:", set_a - set_b)