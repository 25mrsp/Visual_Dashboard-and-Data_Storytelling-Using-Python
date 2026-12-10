
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Read the sales data
df = pd.read_csv("data/Sample_Superstore.csv")

# Show first five rows
print("First Five Records:")
print(df.head())

# Check total rows and columns
print("\nDataset Shape:")
print(df.shape)

# Show column names
print("\nColumn Names:")
print(df.columns)

# Check data types and missing values
print("\nDataset Information:")
df.info()

# Show basic statistics
print("\nStatistical Summary:")
print(df.describe())


# Step 2: Data quality checking


# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check total missing values
print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Check duplicate Row IDs
print("\nDuplicate Row IDs:")
print(df["Row ID"].duplicated().sum())

# Display rows containing missing values
print("\nRows with Missing Values:")
print(df[df.isnull().any(axis=1)])


# Step 3: Data cleaning and preprocessing


# Remove rows with missing sales information
df = df.dropna(subset=["Sales", "Quantity", "Discount", "Profit"])

# Reset index after removing rows
df = df.reset_index(drop=True)

# Convert date columns into datetime format
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%m/%d/%Y"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="%m/%d/%Y"
)

# Check missing values after cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum().sum())

# Check updated dataset shape
print("\nCleaned Dataset Shape:")
print(df.shape)

# Save cleaned dataset
df.to_csv("data/Cleaned_Superstore.csv", index=False)

print("\nCleaned dataset saved successfully!")





# Step 9: Exploratory Data Analysis (EDA)

# 1. Calculate Total Sales
total_sales = df["Sales"].sum()

# 2. Calculate Total Profit
total_profit = df["Profit"].sum()

# 3. Calculate Total Orders
total_orders = df["Order ID"].nunique()

# 4. Calculate Total Quantity Sold
total_quantity = df["Quantity"].sum()

# 5. Calculate Average Order Value
average_order_value = total_sales / total_orders

# Display Analysis Results
print("\n========== SALES ANALYSIS ==========")

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Quantity Sold:", total_quantity)
print("Average Order Value:", round(average_order_value, 2))


# 6. Category-wise Sales Analysis
category_sales = df.groupby("Category")["Sales"].sum()

print("\n========== CATEGORY-WISE SALES ==========")
print(category_sales)


# 7. Region-wise Sales Analysis
region_sales = df.groupby("Region")["Sales"].sum()

print("\n========== REGION-WISE SALES ==========")
print(region_sales)


# 8. Category-wise Profit Analysis
category_profit = df.groupby("Category")["Profit"].sum()

print("\n========== CATEGORY-WISE PROFIT ==========")
print(category_profit)




# Step 10: Monthly Sales Trend Analysis

import matplotlib.pyplot as plt

# Create a month column from Order Date
df["Month"] = df["Order Date"].dt.to_period("M")

# Calculate monthly sales
monthly_sales = df.groupby("Month")["Sales"].sum()

# Display monthly sales
print("\n========== MONTHLY SALES ==========")
print(monthly_sales)

# Create line chart
plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o",
    linewidth=2
)

# Add chart title and labels
plt.title("Monthly Sales Trend", fontsize=16)
plt.xlabel("Month", fontsize=12)
plt.ylabel("Total Sales", fontsize=12)

# Rotate month labels
plt.xticks(rotation=45)

# Add grid
plt.grid(True, linestyle="--", alpha=0.5)

# Adjust chart layout
plt.tight_layout()

# Save chart
plt.savefig("screenshots/monthly_sales_trend.png", dpi=300)

# Display chart
plt.show()




# Step 11: Category-wise Sales Analysis

# Calculate total sales for each category
category_sales = df.groupby("Category")["Sales"].sum()

# Display category-wise sales
print("\n========== CATEGORY-WISE SALES ==========")
print(category_sales)

# Create bar chart
plt.figure(figsize=(9, 5))

plt.bar(category_sales.index, category_sales.values)

# Add title and labels
plt.title("Category-wise Sales", fontsize=16)
plt.xlabel("Product Category")
plt.ylabel("Total Sales")

# Add grid
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save chart
plt.savefig("screenshots/category_wise_sales.png", dpi=300)

# Display chart
plt.show()



# Step 12: Region-wise Sales Distribution

region_sales = df.groupby("Region")["Sales"].sum()

print("\n========== REGION-WISE SALES ==========")
print(region_sales)

plt.figure(figsize=(8, 6))

plt.pie(
    region_sales.values,
    labels=region_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Region-wise Sales Distribution")
plt.tight_layout()

plt.savefig("screenshots/region_wise_sales.png", dpi=300)
plt.show()




# Step 13: Sales vs Profit Analysis

plt.figure(figsize=(9, 6))

plt.scatter(
    df["Sales"],
    df["Profit"],
    alpha=0.5
)

plt.title("Sales vs Profit Analysis")
plt.xlabel("Sales")
plt.ylabel("Profit")

plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig("screenshots/sales_vs_profit.png", dpi=300)
plt.show()





# Step 14: Correlation Matrix

numeric_data = df[["Sales", "Quantity", "Discount", "Profit"]]

correlation = numeric_data.corr()

print("\n========== CORRELATION MATRIX ==========")
print(correlation)

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Sales Data Correlation Matrix")
plt.tight_layout()

plt.savefig("screenshots/correlation_heatmap.png", dpi=300)
plt.show()





# Step 15: Top 10 Products Analysis

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n========== TOP 10 PRODUCTS ==========")
print(top_products)

plt.figure(figsize=(11, 7))

plt.barh(
    top_products.index[::-1],
    top_products.values[::-1]
)

plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product Name")

plt.tight_layout()

plt.savefig("screenshots/top_10_products.png", dpi=300)
plt.show()

