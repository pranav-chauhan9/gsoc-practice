# Lambda, map() and filter()

print("--- Lambda Function ---")

square = lambda number: number ** 2

print("Square of 5:", square(5))


print("\n--- Map Function ---")

numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda number: number ** 2, numbers))

print("Original numbers:", numbers)
print("Squares:", squares)


print("\n--- Filter Function ---")

even_numbers = list(
    filter(lambda number: number % 2 == 0, numbers)
)

print("Even numbers:", even_numbers)


print("\n--- Combining Map and Filter ---")

doubled_even_numbers = list(
    map(
        lambda number: number * 2,
        filter(lambda number: number % 2 == 0, numbers)
    )
)

print("Doubled even numbers:", doubled_even_numbers)