
# Name: Shreeya Rewatkar
# Roll No: RU-25-11389
# Unit: 5
# Question: 5.1
# Pandas Sales Data Cleaning and Analysis

import pandas as pd
import numpy as np

data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile", "Tablet", "Laptop", "Mobile", "Tablet", "Laptop"],
    "Category": ["Electronics", "Electronics", "Electronics", "Electronics", "Electronics", "Electronics", "Electronics", "Electronics", "Electronics", "Electronics"],
    "Quantity": [2, 5, 3, 1, 4, 2, 3, 6, 2, 2],
    "Price": [50000, 15000, 20000, 50000, 15000, np.nan, 50000, 15000, 20000, 50000]
}

df = pd.DataFrame(data)

df.loc[2, "Price"] = np.nan

df = df.drop_duplicates()

df["Price"] = df["Price"].fillna(df["Price"].mean())

df["Total_Sales"] = df["Quantity"] * df["Price"]

print("Cleaned Sales Data:")
print(df)

print("\nTotal Sales:")
print(df["Total_Sales"].sum())

print("\nData using loc:")
print(df.loc[0:2, ["Product", "Total_Sales"]])

print("\nData using iloc:")
print(df.iloc[0:3, 0:4])

print("\nCategory-wise Sales:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "max", "min"]))

print("\nStatistical Summary:")
print(df.describe())
