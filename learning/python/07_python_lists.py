# Python Lists

languages = ["Python", "Java", "C++", "JavaScript"]

print("--- Original List ---")
print(languages)

print("\n--- Access Elements ---")
print("First:", languages[0])
print("Last:", languages[-1])

print("\n--- Add Elements ---")
languages.append("SQL")
languages.insert(1, "HTML")
print(languages)

print("\n--- Remove Elements ---")
languages.remove("Java")
languages.pop()
print(languages)

print("\n--- List Operations ---")
numbers = [5, 2, 8, 1, 9, 3]

print("Original:", numbers)
print("Length:", len(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))

numbers.sort()
print("Sorted:", numbers)

numbers.reverse()
print("Reversed:", numbers)

print("\n--- Loop Through List ---")
for language in languages:
    print(language)
