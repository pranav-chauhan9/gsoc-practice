# Python Modules

# Built-in modules
import datetime
import math
import random

print("--- Math Module ---")
print("Square root:", math.sqrt(64))
print("Factorial:", math.factorial(5))
print("Pi:", math.pi)

print("\n--- Random Module ---")
print("Random number:", random.randint(1, 100))
print("Random choice:", random.choice(["Python", "Java", "C++"]))

print("\n--- Datetime Module ---")
today = datetime.date.today()
print("Today's date:", today)

current_time = datetime.datetime.now()
print("Current time:", current_time.strftime("%H:%M:%S"))
