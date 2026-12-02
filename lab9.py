
# Experiment 9: Data Visualization Using Matplotlib

import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("lab9.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Calculate Revenue
df["Revenue"] = df["Units_Sold"] * df["Unit_Price"]

# Display Retail Sales Dataset
print("----- RETAIL SALES DATASET -----")
print(df.head())

# Total Sales Analysis
print("\nTotal Units Sold:", df["Units_Sold"].sum())
print("Total Revenue: Rs.", df["Revenue"].sum())

# Monthly Revenue Analysis
monthly_sales = df.groupby(
    df["Date"].dt.to_period("M")
)["Revenue"].sum()

print("\n----- MONTHLY REVENUE -----")
print(monthly_sales)

# Category-wise Revenue
category_sales = df.groupby(
    "Category"
)["Revenue"].sum()

print("\n----- CATEGORY-WISE REVENUE -----")
print(category_sales)

# Region-wise Revenue
region_sales = df.groupby(
    "Region"
)["Revenue"].sum()

print("\n----- REGION-WISE REVENUE -----")
print(region_sales)

# Convert monthly index into string
monthly_sales.index = monthly_sales.index.astype(str)

# Create all four visualizations in one window
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Visualization 1: Monthly Revenue Line Chart
axes[0, 0].plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o",
    linewidth=2,
    label="Monthly Revenue"
)

axes[0, 0].set_title("Monthly Retail Revenue")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Revenue (Rs.)")
axes[0, 0].legend()
axes[0, 0].grid(True, linestyle="--", alpha=0.5)

# Visualization 2: Category-wise Bar Chart
category_sales.plot(
    kind="bar",
    color="lightgreen",
    edgecolor="black",
    ax=axes[0, 1]
)

axes[0, 1].set_title("Category-wise Revenue Comparison")
axes[0, 1].set_xlabel("Product Category")
axes[0, 1].set_ylabel("Revenue (Rs.)")
axes[0, 1].tick_params(axis="x", rotation=0)
axes[0, 1].grid(axis="y", linestyle="--", alpha=0.5)

# Visualization 3: Region-wise Pie Chart
axes[1, 0].pie(
    region_sales,
    labels=region_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

axes[1, 0].set_title("Region-wise Revenue Distribution")

# Visualization 4: Units Sold vs Revenue
axes[1, 1].scatter(
    df["Units_Sold"],
    df["Revenue"],
    color="red",
    marker="o"
)

axes[1, 1].set_title("Units Sold vs Revenue")
axes[1, 1].set_xlabel("Units Sold")
axes[1, 1].set_ylabel("Revenue (Rs.)")
axes[1, 1].grid(True, linestyle="--", alpha=0.5)

# Adjust layout
plt.tight_layout()

# Display all graphs
plt.show()

print("\nData Visualization Completed Successfully!")
