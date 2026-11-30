
import pandas as pd
from pathlib import Path

# Step 1: Load cleaned datasets
customers = pd.read_csv("data/processed/day3/cleaned_customers.csv")
orders = pd.read_csv("data/processed/day3/cleaned_orders.csv")
products = pd.read_csv("data/processed/day3/cleaned_products.csv")

print("All datasets loaded successfully!")

# Step 2: Merge orders with customers
order_cust = orders.merge(
    customers,
    on="Customer_ID",
    how="left",
    validate="many_to_one"
)

# Step 3: Merge with products
full_df = order_cust.merge(
    products,
    on="Product_ID",
    how="left",
    validate="many_to_one",
    suffixes=("_order", "_product")
)

# Step 4: Validate merged dataset
print("\nDATA INTEGRITY CHECKS")

assert full_df.shape[0] == orders.shape[0], (
    "Row count changed after join!"
)

assert not full_df.duplicated().any(), (
    "Duplicate rows introduced!"
)

assert full_df["Name"].notna().all(), (
    "Some customer records were not matched!"
)

assert full_df["Product_Name"].notna().all(), (
    "Some product records were not matched!"
)

print("Original order count:", len(orders))
print("Combined row count:", len(full_df))
print("Duplicate rows:", full_df.duplicated().sum())
print("Unmatched customers:", full_df["Name"].isna().sum())
print("Unmatched products:", full_df["Product_Name"].isna().sum())

print("\nAll data integrity checks passed!")

# Step 5: Display dataset information
print("\nCombined Dataset Shape:", full_df.shape)

print("\nColumn Names:")
print(full_df.columns.tolist())

print("\nFirst 5 Rows:")
print(full_df.head())

print("\nMissing Values:")
print(full_df.isnull().sum())

# Step 6: Save combined dataset
output_path = Path("data/processed/day4/crewai_full_data.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

full_df.to_csv(output_path, index=False)

print("\nCombined dataset saved successfully!")
print("Output:", output_path)
