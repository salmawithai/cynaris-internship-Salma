
"""
Week 1 - Day 1: NumPy Fundamentals
Multi-Agent AI/ML Internship Project

Topics:
1. NumPy arrays: 1D, 2D, and 3D
2. Array dimensions and shapes
3. Broadcasting and vectorized operations
4. Matrix multiplication
5. Statistics using real CSV data
"""

from pathlib import Path

import numpy as np
import pandas as pd


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[3]
DATA_PATH = PROJECT_ROOT / "data" / "raw"

# --------------------------------------------------
# 1. CREATE A 1D ARRAY
# --------------------------------------------------

array_1d = np.array([10, 20, 30, 40, 50])

print("\n1. ONE-DIMENSIONAL ARRAY")
print(array_1d)
print("Shape:", array_1d.shape)
print("Dimensions:", array_1d.ndim)


# --------------------------------------------------
# 2. CREATE A 2D ARRAY
# --------------------------------------------------

array_2d = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print("\n2. TWO-DIMENSIONAL ARRAY")
print(array_2d)
print("Shape:", array_2d.shape)
print("Dimensions:", array_2d.ndim)


# --------------------------------------------------
# 3. CREATE A 3D ARRAY
# --------------------------------------------------

array_3d = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print("\n3. THREE-DIMENSIONAL ARRAY")
print(array_3d)
print("Shape:", array_3d.shape)
print("Dimensions:", array_3d.ndim)


# --------------------------------------------------
# 4. BROADCASTING
# --------------------------------------------------

prices = np.array([100, 200, 300])
tax = 10

prices_with_tax = prices + tax

print("\n4. NUMPY BROADCASTING")
print("Original prices:", prices)
print("Tax:", tax)
print("Prices with tax:", prices_with_tax)


# --------------------------------------------------
# 5. VECTORIZED OPERATIONS
# --------------------------------------------------

numbers = np.array([1, 2, 3, 4, 5])

doubled = numbers * 2
squared = numbers ** 2

print("\n5. VECTORIZED OPERATIONS")
print("Original:", numbers)
print("Doubled:", doubled)
print("Squared:", squared)


# --------------------------------------------------
# 6. MATRIX MULTIPLICATION
# --------------------------------------------------

matrix_a = np.array([
    [1, 2],
    [3, 4]
])

matrix_b = np.array([
    [5, 6],
    [7, 8]
])

result = np.matmul(matrix_a, matrix_b)

print("\n6. MATRIX MULTIPLICATION")
print("Matrix A:")
print(matrix_a)

print("Matrix B:")
print(matrix_b)

print("Multiplication Result:")
print(result)


# --------------------------------------------------
# 7. STATISTICS USING REAL CSV DATA
# --------------------------------------------------

# Load datasets using project-relative paths
orders = pd.read_csv(DATA_PATH / "orders.csv")
products = pd.read_csv(DATA_PATH / "products.csv")

# Merge using Product_ID
merged_data = pd.merge(
    orders,
    products[["Product_ID", "Price (INR)"]],
    on="Product_ID",
    how="inner"
)

# Convert required columns to numeric values
merged_data["Quantity"] = pd.to_numeric(
    merged_data["Quantity"], errors="coerce"
)

merged_data["Price (INR)"] = pd.to_numeric(
    merged_data["Price (INR)"], errors="coerce"
)

# Remove rows with missing or invalid values
clean_data = merged_data.dropna(
    subset=["Quantity", "Price (INR)"]
)

# Convert columns into NumPy arrays
quantity = clean_data["Quantity"].to_numpy()
price = clean_data["Price (INR)"].to_numpy()

# Calculate statistics
mean_quantity = np.mean(quantity)
std_quantity = np.std(quantity)

# Calculate correlation safely
if (
    len(quantity) > 1
    and np.std(quantity) > 0
    and np.std(price) > 0
):
    correlation = np.corrcoef(quantity, price)[0, 1]
else:
    correlation = np.nan

print("\n7. STATISTICS USING REAL CSV DATA")
print("Merged dataset shape:", merged_data.shape)
print("Clean dataset shape:", clean_data.shape)

print("\nMean Quantity:", round(mean_quantity, 2))
print("Standard Deviation of Quantity:", round(std_quantity, 2))
print("Correlation between Quantity and Price:", round(correlation, 4))