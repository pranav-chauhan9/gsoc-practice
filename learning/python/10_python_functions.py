# Python Functions

# 1. Basic Function
def greet():
    print("Welcome to Python Functions!")


greet()


# 2. Function with Parameters
def greet_user(name):
    print(f"Hello, {name}!")


greet_user("Pranav")


# 3. Function with Return Value
def add(a, b):
    return a + b


result = add(10, 20)
print("Addition:", result)


# 4. Default Arguments
def introduce(name, course="B.Tech CSE"):
    print(f"My name is {name}. I study {course}.")


introduce("Pranav")
introduce("Pranav", "Computer Science")


# 5. Keyword Arguments
def student_info(name, year):
    print(f"Name: {name}, Year: {year}")


student_info(year=3, name="Pranav")


# 6. Even or Odd Function
def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    return "Odd"


print("10 is:", check_even_odd(10))
print("7 is:", check_even_odd(7))


# 7. Function with Multiple Arguments
def calculate_average(*numbers):
    if not numbers:
        return 0

    return sum(numbers) / len(numbers)


print("Average:", calculate_average(80, 85, 90, 95))
