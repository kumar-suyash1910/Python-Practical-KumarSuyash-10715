# Program 5.1 End-to-End Sales Data Cleaning & Aggregation
# Topics: Series, DataFrames, Indexing, Alignment & Cleaning.
# Program:

# End-to-End Sales Data Cleaning and Aggregation

import pandas as pd
import numpy as np

# Step 1: Create sales data
data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108,
                 109, 110, 111, 112, 113, 114, 115, 115, 101],
    "Date": ["2026-01-01", "2026-01-02", "2026-01-03",
             "2026-01-04", "2026-01-05", "2026-01-06",
             "2026-01-07", "2026-01-08", "2026-01-09",
             "2026-01-10", "2026-01-11", "2026-01-12",
             "2026-01-13", "2026-01-14", "2026-01-15",
             "2026-01-15", "2026-01-01"],
    "Region": ["North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East",
               "East", "North"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics",
                 "Food", "Clothing", "Electronics", "Food",
                 "Clothing", "Electronics", "Food", "Clothing",
                 "Electronics", "Food", "Clothing", "Clothing",
                 "Electronics"],
    "Product": ["Laptop", "Shirt", "Rice", "Mobile", "Sugar",
                "Jeans", "Tablet", "Wheat", "Shoes", "Laptop",
                "Rice", "Shirt", "Mobile", "Sugar", "Jeans",
                "Jeans", "Laptop"],
    "Units_Sold": [2, 5, 10, 3, np.nan, 8, 4, 6, 7,
                   2, 12, 5, 3, 9, 4, 4, 2],
    "Unit_Price": [50000, 800, 50, 15000, 45, 1200,
                   20000, 40, 1500, 50000, 50, 800,
                   15000, 45, 1200, 1200, 50000]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Step 2: Remove duplicate records
df = df.drop_duplicates()

# Step 3: Fill missing values using column median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

# Step 4: Calculate total sales using Series arithmetic
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

# Step 5: Data alignment using Series
discount = pd.Series([100, 200, 300], index=[0, 1, 2])
df["Discount"] = discount
df["Discount"] = df["Discount"].fillna(0)

# Step 6: Filter data using loc
filtered = df.loc[df["Total_Sales"] >= 1000]

print("\nFiltered Sales Data:")
print(filtered)

# Step 7: Group by Region
print("\nRegion Wise Summary:")
region_summary = df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
)
print(region_summary)

# Step 8: Group by Category
print("\nCategory Wise Summary:")
category_summary = df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
)
print(category_summary)

# Step 9: Display final data
print("\nFinal Cleaned Data:")
print(df)

# Step 10: Save cleaned data
df.to_csv("cleaned_sales.csv", index=False)

print("\nFile saved successfully!")

# Sample Output :

# Original Data:
#     Order_ID  Region  Category  ...

# Filtered Sales Data:
#     Order_ID  Total_Sales
# 0        101     100000
# 1        102       4000
# 2        103        500
# ...

# Region Wise Summary:
#              sum       mean  count
# Region
# East       ...
# North      ...
# South      ...
# West       ...

# Category Wise Summary:
#              sum       mean  count
# Category
# Clothing   ...
# Electronics ...
# Food       ...

# File saved successfully!