# Week 1 – Day 1: NumPy Fundamentals

## 1. Objective

To understand NumPy fundamentals and perform array operations, broadcasting, vectorization, matrix multiplication, and statistical calculations using real-world CSV datasets.

## 2. Completed Tasks

- Installed and verified NumPy in the project virtual environment.
- Created 1D, 2D, and 3D NumPy arrays.
- Checked array shapes and dimensions using `shape` and `ndim`.
- Practiced NumPy broadcasting.
- Performed vectorized operations without using Python loops.
- Performed matrix multiplication using `np.matmul()`.
- Loaded real-world `orders.csv` and `products.csv` datasets using Pandas.
- Merged datasets using `Product_ID`.
- Used `pathlib` for project-relative dataset paths.
- Converted Pandas columns into NumPy arrays.
- Handled missing and invalid numeric values before calculating statistics.
- Calculated mean, standard deviation, and correlation using NumPy.
- Added a safety check for correlation calculations when data is insufficient or has constant values.
- Verified Python syntax using `py_compile`.
- Completed two CIA Full Stack Mentor Mode review interactions.

## 3. Execution Results

| Operation             | Result                 |
| --------------------- | ---------------------- |
| 1D Array Shape        | (5,)                   |
| 2D Array Shape        | (2, 3)                 |
| 3D Array Shape        | (2, 2, 2)              |
| Broadcasting          | [110, 210, 310]        |
| Vectorized Doubling   | [2, 4, 6, 8, 10]       |
| Matrix Multiplication | [[19, 22], [43, 50]]   |
| Merged Dataset        | 1000 rows × 11 columns |
| Clean Dataset         | 1000 rows × 11 columns |
| Mean Quantity         | 3.04                   |
| Standard Deviation    | 1.43                   |
| Correlation           | 0.0008                 |
| Python Syntax Check   | Passed                 |

## 4. Learning Outcomes

- Understood the differences between 1D, 2D, and 3D NumPy arrays.
- Learned how NumPy broadcasting performs operations between arrays and scalar values.
- Understood why vectorized operations are useful instead of Python loops.
- Learned matrix multiplication using NumPy.
- Practiced loading and merging real-world CSV datasets.
- Understood how to calculate basic statistical measurements using NumPy.
- Learned how to handle missing values and validate correlation calculations.
- Improved Python project organization using `pathlib`.

## 5. CIA Review

- Completed CIA Full Stack Mentor Mode review – Interaction 1.
- Completed CIA Full Stack Mentor Mode review – Interaction 2.
- Reviewed code quality, imports, file paths, data handling, and statistical calculations.
- Applied recommended improvements and verified the updated code.

## 6. Evidence

- Screenshot: `docs/evidence/week01/day01/day1_numpy_execution.png`
- Source code: `weeks/week01/day01/numpy_fundamentals.py`

## 7. Pending Tasks

- Final updated execution screenshot captured and saved.
- Complete the required Git commits.
- Push the branch `feat/aiml-W1-salma`.
- Create or update the pull request.

## 8. Self-Assessment

I successfully completed the NumPy fundamentals practical using real-world Indian retail datasets. I practiced array creation, broadcasting, vectorization, matrix multiplication, and statistical calculations. I also improved my code based on CIA mentor feedback and verified that the updated script executes successfully.

