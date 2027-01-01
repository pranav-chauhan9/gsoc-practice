# Python Conditional Statements

marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 40:
    print("Grade: D")
else:
    print("Result: Needs improvement")

# Even or Odd
number = int(input("\nEnter a number: "))

if number % 2 == 0:
    print(number, "is Even")
else:
    print(number, "is Odd")

# Positive, Negative or Zero
number = int(input("\nEnter another number: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")
