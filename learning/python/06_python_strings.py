# Python Strings

text = "Python Programming"

print("--- Basic Operations ---")
print("Original:", text)
print("Length:", len(text))
print("First character:", text[0])
print("Last character:", text[-1])

print("\n--- String Methods ---")
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Title:", text.title())
print("Replace:", text.replace("Python", "Web"))
print("Count of m:", text.count("m"))
print("Starts with Python:", text.startswith("Python"))

print("\n--- String Slicing ---")
print("First six characters:", text[0:6])
print("Last eleven characters:", text[7:])
print("Reverse:", text[::-1])

print("\n--- User Input ---")
name = input("Enter your name: ")
print(f"Hello, {name}! Welcome to Python.")
