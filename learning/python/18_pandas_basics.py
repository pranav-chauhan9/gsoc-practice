# Pandas Basics

import pandas as pd

print("--- Creating a DataFrame ---")

data = {
    "Name": ["Aman", "Riya", "Rahul", "Priya"],
    "Age": [20, 21, 22, 20],
    "Marks": [85, 92, 78, 95],
}

df = pd.DataFrame(data)

print(df)


print("\n--- DataFrame Information ---")

print("Columns:", list(df.columns))
print("Shape:", df.shape)


print("\n--- Selecting Columns ---")

print("Names:")
print(df["Name"])


print("\n--- Filtering Data ---")

high_scores = df[df["Marks"] >= 85]

print(high_scores)


print("\n--- Statistical Analysis ---")

print("Average marks:", df["Marks"].mean())
print("Highest marks:", df["Marks"].max())
print("Lowest marks:", df["Marks"].min())
