
# Name: Shreeya Rewatkar
# Roll No: RU-25-11389
# Unit: 5
# Question: 5.2
# Student Performance Analysis using Pandas and Matplotlib

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Amit", "Riya", "Rahul", "Sneha", "Karan", "Priya", "Rohit", "Neha", "Ankit", "Pooja",
             "Vikas", "Simran", "Arjun", "Kavya", "Manish", "Isha", "Varun", "Tanya", "Mohit", "Anjali"],
    "Marks": [85, 72, 90, 65, 45, 88, 55, 78, 92, 60, 35, 81, 74, 95, 50, 68, 87, 40, 76, 83]
}

df = pd.DataFrame(data)

df["Result"] = df["Marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")

print("Student Performance Data:")
print(df)

plt.figure(figsize=(10, 5))
plt.bar(df["Name"], df["Marks"])
plt.title("Student-wise Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

result_count = df["Result"].value_counts()

plt.figure(figsize=(6, 6))
plt.pie(result_count, labels=result_count.index, autopct="%1.1f%%")
plt.title("Pass and Fail Percentage")
plt.savefig("pie_chart.png", dpi=300)
plt.show()

plt.figure(figsize=(8, 5))
plt.hist(df["Marks"], bins=5, edgecolor="black")
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.savefig("histogram.png", dpi=300)
plt.show()

print("\nAverage Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())
print("\nCharts saved successfully.")
