import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read the CSV file
df = pd.read_csv("sales_data.csv")

# Display complete dataset
print("===== SALES DATASET =====")
print(df)

# Display first 5 rows
print("\n===== FIRST 5 ROWS =====")
print(df.head())

# Display last 5 rows
print("\n===== LAST 5 ROWS =====")
print(df.tail())

# Shape of dataset
print("\n===== SHAPE OF DATASET =====")
print(df.shape)

# Column names
print("\n===== COLUMN NAMES =====")
print(df.columns)

# Dataset information
print("\n===== DATASET INFORMATION =====")
df.info()

# Statistical summary
print("\n===== STATISTICAL SUMMARY =====")
print(df.describe())
# Check missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Check duplicate rows
print("\n===== DUPLICATE ROWS =====")
print(df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

print("\nDuplicate rows removed successfully.")

# Convert Date column to datetime format
df["Date"] = pd.to_datetime(df["Date"])

# Create a new Month column
df["Month"] = df["Date"].dt.month_name()

print("\n===== DATASET WITH MONTH COLUMN =====")
print(df[["Date", "Month"]])

# Calculate Profit
df["Profit"] = df["Sales"] - df["Cost"]

print("\n===== DATASET WITH PROFIT =====")
print(df[["Product", "Sales", "Cost", "Profit"]])

# Monthly Sales Analysis
monthly_sales = df.groupby("Month")["Sales"].sum()

print("\n===== MONTHLY SALES =====")
print(monthly_sales)

# Monthly Sales Chart
plt.figure(figsize=(8,5))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.grid(True)

plt.savefig("monthly_sales.png")

plt.show()

# Product-wise Sales Analysis
product_sales = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

print("\n===== PRODUCT-WISE SALES =====")
print(product_sales)

plt.figure(figsize=(10,5))

product_sales.plot(kind="bar")

plt.title("Product-wise Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("product_sales.png")

plt.show()

# Category-wise Sales Analysis
category_sales = df.groupby("Category")["Sales"].sum()

print("\n===== CATEGORY-WISE SALES =====")
print(category_sales)

plt.figure(figsize=(6,6))

category_sales.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Category-wise Sales")

plt.ylabel("")

plt.savefig("category_sales.png")

plt.show()

# Region-wise Sales Analysis
region_sales = df.groupby("Region")["Sales"].sum()

print("\n===== REGION-WISE SALES =====")
print(region_sales)

plt.figure(figsize=(7,5))

region_sales.plot(kind="bar")

plt.title("Region-wise Sales")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.xticks(rotation=0)

plt.savefig("region_sales.png")

plt.show()
# Profit Distribution Histogram
plt.figure(figsize=(8,5))

plt.hist(df["Profit"], bins=6)

plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Number of Products")

plt.grid(True)

plt.savefig("profit_distribution.png")

plt.show()