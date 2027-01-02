# Python Fundamentals

## 1. Introduction to Python

Python is a high-level, general-purpose programming language known for its readable syntax and large ecosystem.

### Features
- Easy-to-read syntax
- Object-oriented programming
- Cross-platform support
- Large collection of libraries
- Useful for web development, automation and AI/ML

---

## 2. Variables

Variables store data values.

```python
name = "Pranav"
age = 20
cgpa = 8.5
is_student = True

print(name)
print(age)
print(cgpa)
print(is_student)
```

---

## 3. Data Types

| Data type | Example |
|---|---|
| int | `age = 20` |
| float | `price = 99.5` |
| str | `name = "Python"` |
| bool | `active = True` |
| list | `[1, 2, 3]` |
| tuple | `(1, 2, 3)` |
| set | `{1, 2, 3}` |
| dict | `{"name": "Pranav"}` |

Check a variable's type:

```python
number = 10
print(type(number))
```

---

## 4. Input and Output

```python
name = input("Enter your name: ")
print("Hello,", name)
```

Convert input into an integer:

```python
age = int(input("Enter your age: "))
print(age)
```

---

## 5. Operators

### Arithmetic operators

```python
a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a**b)
```

### Comparison operators

```python
print(10 > 5)
print(10 < 5)
print(10 == 10)
print(10 != 5)
```

### Logical operators

```python
age = 20

print(age >= 18 and age <= 25)
print(age < 18 or age > 60)
print(not age < 18)
```

---

## 6. Conditional Statements

```python
marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 40:
    print("Pass")
else:
    print("Fail")
```

---

## 7. Loops

### For loop

```python
for i in range(1, 6):
    print(i)
```

### While loop

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

### Break and continue

```python
for i in range(1, 6):
    if i == 3:
        continue

    if i == 5:
        break

    print(i)
```

---

## 8. Strings

```python
text = "Python Programming"

print(text.upper())
print(text.lower())
print(text.title())
print(len(text))
print(text.replace("Python", "Web"))
print(text[0])
print(text[0:6])
```

### String formatting

```python
name = "Pranav"
language = "Python"

print(f"{name} is learning {language}.")
```

---

## 9. Lists

Lists store multiple values and can be modified.

```python
languages = ["Python", "Java", "C++"]

languages.append("JavaScript")
languages.remove("Java")

print(languages)
print(languages[0])
print(len(languages))
```

Useful methods:
- `append()`
- `remove()`
- `pop()`
- `sort()`
- `reverse()`

---

## 10. Tuples

Tuples store multiple values and cannot be modified after creation.

```python
coordinates = (10, 20)

print(coordinates[0])
print(coordinates[1])
```

---

## 11. Sets

Sets store unique values.

```python
numbers = {1, 2, 2, 3, 4}

numbers.add(5)
numbers.remove(2)

print(numbers)
```

---

## 12. Dictionaries

Dictionaries store key-value pairs.

```python
student = {"name": "Pranav", "course": "B.Tech CSE", "language": "Python"}

print(student["name"])

student["year"] = 3

print(student)
```

---

## 13. Functions

Functions are reusable blocks of code.

```python
def add(a, b):
    return a + b


result = add(10, 20)
print(result)
```

### Default arguments

```python
def greet(name="Student"):
    print(f"Hello, {name}")


greet()
greet("Pranav")
```

---

## 14. Object-Oriented Programming

### Class and object

```python
class Student:
    def __init__(self, name, course):
        self.name = name
        self.course = course

    def display(self):
        print(self.name, self.course)


student1 = Student("Pranav", "B.Tech CSE")
student1.display()
```

### Inheritance

```python
class Animal:
    def speak(self):
        print("Animal makes a sound")


class Dog(Animal):
    def bark(self):
        print("Dog barks")


dog = Dog()
dog.speak()
dog.bark()
```

---

## 15. Exception Handling

Handle errors without unexpectedly stopping your program.

```python
try:
    number = int(input("Enter a number: "))
    print(100 / number)

except ValueError:
    print("Please enter a valid integer.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

finally:
    print("Program finished.")
```

---

## 16. File Handling

### Write to a file

```python
with open("example.txt", "w") as file:
    file.write("Learning Python")
```

### Read from a file

```python
with open("example.txt", "r") as file:
    content = file.read()
    print(content)
```

---

## 17. Modules

Modules allow you to reuse code.

```python
import math

print(math.sqrt(25))
print(math.factorial(5))
```

---

## 18. List Comprehension

A concise way to create lists.

```python
squares = [number**2 for number in range(1, 6)]

print(squares)
```

---

## 19. Virtual Environments and pip

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install a package:

```powershell
python -m pip install requests
```

List installed packages:

```powershell
python -m pip list
```

---

## 20. Practice Exercises

1. Print your name, course and university.
2. Check whether a number is even or odd.
3. Find the largest of three numbers.
4. Print numbers from 1 to 100.
5. Calculate the sum of numbers from 1 to 100.
6. Reverse a string.
7. Count vowels in a string.
8. Find the largest number in a list.
9. Create a dictionary representing a student.
10. Create a class named `Student` with a display method.

---

## 21. Learning Checklist

- [ ] Introduction to Python
- [ ] Variables and data types
- [ ] Input and output
- [ ] Operators
- [ ] Conditional statements
- [ ] Loops
- [ ] Strings
- [ ] Lists, tuples and sets
- [ ] Dictionaries
- [ ] Functions
- [ ] Object-oriented programming
- [ ] Exception handling
- [ ] File handling
- [ ] Modules
- [ ] List comprehension
- [ ] Virtual environments and pip
- [ ] Practice exercises

**Goal:** Understand the fundamentals and write small Python programs independently before moving to advanced Python, FastAPI and AI/ML.
## Best Practices for Python Development

Follow these practices when writing Python programs:

1. Use meaningful variable and function names.
2. Follow PEP 8 coding conventions.
3. Write small functions that perform one task.
4. Handle exceptions properly.
5. Add comments where the logic needs clarification.
6. Use virtual environments for project dependencies.
7. Write unit tests for important functions.
8. Use Git to track changes.

### Example: Writing a Clean Function

```python
def calculate_average(numbers: list[float]) -> float:
    """Calculate the average of a list of numbers."""
    if not numbers:
        raise ValueError("The list cannot be empty")

    return sum(numbers) / len(numbers)


scores = [80, 90, 85]
print(calculate_average(scores))