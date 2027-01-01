# NumPy Basics

import numpy as np

print("--- NumPy Arrays ---")

numbers = np.array([10, 20, 30, 40, 50])

print("Array:", numbers)
print("First element:", numbers[0])
print("Array shape:", numbers.shape)


print("\n--- Array Operations ---")

print("Addition:", numbers + 5)
print("Multiplication:", numbers * 2)


print("\n--- Statistical Operations ---")

print("Sum:", np.sum(numbers))
print("Mean:", np.mean(numbers))
print("Maximum:", np.max(numbers))
print("Minimum:", np.min(numbers))
