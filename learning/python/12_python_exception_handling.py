# Python Exception Handling

print("--- Value Error ---")

try:
    number = int(input("Enter an integer: "))
    print("Number:", number)

except ValueError:
    print("Invalid input! Please enter an integer.")


print("\n--- Zero Division Error ---")

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b
    print("Result:", result)

except ValueError:
    print("Please enter valid numbers.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

finally:
    print("Division operation completed.")


print("\n--- Custom Exception ---")

age = int(input("Enter your age: "))

try:
    if age < 0:
        raise ValueError("Age cannot be negative.")

    print("Age:", age)

except ValueError as error:
    print("Error:", error)
