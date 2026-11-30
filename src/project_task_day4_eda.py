import pandas as pd
import numpy as np
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# --------------------------------------------------
# 1. LOAD COMBINED DATASET
# --------------------------------------------------

df = pd.read_csv("data/processed/day4/crewai_full_data.csv")

# --------------------------------------------------
# 2. CONVERT IDENTIFIERS TO STRING
# --------------------------------------------------

identifier_cols = ["Order_ID", "Product_ID", "Contact_Number"]

for col in identifier_cols:
    df[col] = df[col].astype("string")

# --------------------------------------------------
# 3. CONVERT DATE COLUMNS TO DATETIME
# --------------------------------------------------

df["Order_Date"] = pd.to_datetime(
    df["Order_Date"], errors="coerce"
)

df["Delivery_Date"] = pd.to_datetime(
    df["Delivery_Date"], errors="coerce"
)

print("Date columns converted successfully!")

# --------------------------------------------------
# 4. CREATE ORDER VALUE FEATURE
# --------------------------------------------------

df["Order_Value"] = df["Quantity"] * df["Price (INR)"]

# --------------------------------------------------
# 5. CREATE EVIDENCE FOLDERS
# --------------------------------------------------

output_dir = Path("docs/evidence/day4_eda")
output_dir.mkdir(parents=True, exist_ok=True)

summary_path = output_dir / "eda_summary.txt"

print("=" * 60)
print("WEEK 1 DAY 4 - EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# --------------------------------------------------
# 6. DATASET INFORMATION
# --------------------------------------------------

print("\n1. DATASET SHAPE")
print(df.shape)

print("\n2. DATASET INFO")
df.info()

print("\n3. DESCRIPTIVE STATISTICS")
print(df.describe(include="all").to_string())

print("\n4. MISSING VALUES")
print(df.isnull().sum().to_string())

print("\nTotal missing values:", df.isnull().sum().sum())

# --------------------------------------------------
# 7. DATASET DATE RANGE
# --------------------------------------------------

print("\n5. ORDER DATE RANGE")
print("Start date:", df["Order_Date"].min())
print("End date:", df["Order_Date"].max())

# --------------------------------------------------
# 8. SAVE EDA SUMMARY TO TEXT FILE
# --------------------------------------------------

with open(summary_path, "w", encoding="utf-8") as file:

    file.write("WEEK 1 DAY 4 - EDA SUMMARY\n")
    file.write("=" * 60 + "\n\n")

    file.write("DATASET SHAPE\n")
    file.write(str(df.shape) + "\n\n")

    file.write("DATASET INFORMATION\n")
    df.info(buf=file)

    file.write("\n\nDESCRIPTIVE STATISTICS\n")
    file.write(df.describe(include="all").to_string())

    file.write("\n\nMISSING VALUES\n")
    file.write(df.isnull().sum().to_string())

    file.write(
        "\n\nTOTAL MISSING VALUES: "
        + str(df.isnull().sum().sum())
    )

    file.write("\n\nORDER DATE RANGE\n")
    file.write(f"Start: {df['Order_Date'].min()}\n")
    file.write(f"End: {df['Order_Date'].max()}\n")

print("\nEDA summary saved:", summary_path)

# --------------------------------------------------
# 9. SELECT MEANINGFUL NUMERIC COLUMNS
# --------------------------------------------------

numeric_cols = ["Quantity", "Price (INR)", "Order_Value"]

print("\n6. NUMERIC COLUMNS")
print(numeric_cols)

# --------------------------------------------------
# 10. NUMERIC DISTRIBUTION PLOTS
# --------------------------------------------------

for col in numeric_cols:

    plt.figure(figsize=(8, 5))

    sns.histplot(
        df[col].dropna(),
        kde=True,
        bins=30
    )

    plt.title(f"Distribution of {col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.tight_layout()

    filename = (
        col.lower()
        .replace(" ", "_")
        .replace("(", "")
        .replace(")", "")
    )

    plt.savefig(output_dir / f"distribution_{filename}.png")
    plt.close()

print("\nDistribution plots saved.")

# --------------------------------------------------
# 11. CORRELATION HEATMAP
# --------------------------------------------------

correlation = df[numeric_cols].corr()

mask = np.triu(
    np.ones_like(correlation, dtype=bool)
)

plt.figure(figsize=(9, 6))

sns.heatmap(
    correlation,
    mask=mask,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    square=True
)

plt.title("Correlation Heatmap")
plt.tight_layout()

plt.savefig(output_dir / "correlation_heatmap.png")
plt.close()

print("Correlation heatmap saved.")

# --------------------------------------------------
# 12. TOP 10 CATEGORY COUNTS AND PERCENTAGES
# --------------------------------------------------

category_cols = [
    "Category",
    "City",
    "Gender",
    "Occasion_product"
]

for col in category_cols:

    counts = df[col].value_counts().head(10)

    percentages = (
        df[col].value_counts(normalize=True).head(10) * 100
    )

    results = pd.DataFrame({
        "Count": counts,
        "Percentage": percentages.round(2)
    })

    plt.figure(figsize=(9, 5))

    sns.barplot(
        x=counts.values,
        y=counts.index
    )

    plt.title(f"Top 10 {col} Counts")
    plt.xlabel("Number of Orders")
    plt.ylabel(col)
    plt.tight_layout()

    plt.savefig(output_dir / f"{col.lower()}_top10.png")
    plt.close()

    print(f"\nTop 10 {col}:")
    print(results.to_string())

# --------------------------------------------------
# 13. BUSINESS ANALYSIS
# --------------------------------------------------

total_orders = df["Order_ID"].nunique()
total_quantity = df["Quantity"].sum()
total_value = df["Order_Value"].sum()
average_value = df["Order_Value"].mean()

print("\n7. BUSINESS SUMMARY")

print("Total orders:", total_orders)
print("Total quantity sold:", total_quantity)

print("Total calculated order value (INR):", total_value)

print(
    "Average calculated order value (INR):",
    round(average_value, 2)
)

# --------------------------------------------------
# 14. TOP 5 PRODUCTS BY QUANTITY
# --------------------------------------------------

print("\n8. TOP 5 PRODUCTS BY QUANTITY")

top_products = (
    df.groupby("Product_Name")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print(top_products)

# --------------------------------------------------
# 15. TOP 5 CITIES BY ORDER VALUE
# --------------------------------------------------

print("\n9. TOP 5 CITIES BY ORDER VALUE")

top_cities = (
    df.groupby("City")["Order_Value"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print(top_cities)

# --------------------------------------------------
# 16. REVENUE CONTRIBUTION ANALYSIS
# --------------------------------------------------

print("\n10. REVENUE CONTRIBUTION")

product_value = (
    df.groupby("Product_Name")["Order_Value"]
    .sum()
    .sort_values(ascending=False)
)

city_value = (
    df.groupby("City")["Order_Value"]
    .sum()
    .sort_values(ascending=False)
)

top_product = product_value.index[0]
top_city = city_value.index[0]

product_contribution = (
    product_value.iloc[0] / total_value
) * 100

city_contribution = (
    city_value.iloc[0] / total_value
) * 100

print(
    f"Top product: {top_product} "
    f"({product_contribution:.2f}% of calculated order value)"
)

print(
    f"Top city: {top_city} "
    f"({city_contribution:.2f}% of calculated order value)"
)

# --------------------------------------------------
# 17. ACTIONABLE BUSINESS RECOMMENDATIONS
# --------------------------------------------------

print("\n11. BUSINESS RECOMMENDATIONS")

print(
    "1. Focus marketing campaigns on popular categories "
    "such as Colors and Sweets."
)

print(
    "2. Study customer preferences for Anniversary and "
    "Holi occasions to improve targeted promotions."
)

print(
    "3. Analyze high-performing cities such as Imphal "
    "to identify opportunities for business growth."
)

print(
    "4. Monitor top-selling products to improve inventory "
    "planning."
)

# --------------------------------------------------
# 18. SAVE ANALYTICAL DATASET
# --------------------------------------------------

df.to_csv(
    "data/processed/day4/crewai_full_data.csv",
    index=False
)

print("\nUpdated analytical dataset saved.")

# --------------------------------------------------
# 19. COMPLETION MESSAGE
# --------------------------------------------------

print("\nAll graphs saved in:", output_dir)
print("EDA summary saved in:", summary_path)

print("\nEDA completed successfully!")

