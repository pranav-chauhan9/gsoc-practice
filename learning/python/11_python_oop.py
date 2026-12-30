# Python Object-Oriented Programming

# 1. Class and Object

class Student:

    def __init__(self, name, course, year):
        self.name = name
        self.course = course
        self.year = year

    def display(self):
        print("Name:", self.name)
        print("Course:", self.course)
        print("Year:", self.year)


student1 = Student("Pranav", "B.Tech CSE", 3)

print("--- Student Details ---")
student1.display()


# 2. Inheritance

class Animal:

    def speak(self):
        print("Animal makes a sound")


class Dog(Animal):

    def bark(self):
        print("Dog barks")


print("\n--- Inheritance ---")

dog = Dog()
dog.speak()
dog.bark()


# 3. Encapsulation

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance


account = BankAccount(5000)

print("\n--- Encapsulation ---")
print("Balance:", account.get_balance())


# 4. Polymorphism

class Cat:

    def speak(self):
        print("Cat meows")


class Cow:

    def speak(self):
        print("Cow moos")


print("\n--- Polymorphism ---")

animals = [Cat(), Cow(), Dog()]

for animal in animals:
    if isinstance(animal, Dog):
        animal.bark()
    else:
        animal.speak()