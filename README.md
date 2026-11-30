# Cynaris AI/ML Internship – Week 1

## Project Overview

This repository contains my Week 1 AI/ML internship tasks, covering Python environment setup, data manipulation, data cleaning, exploratory data analysis (EDA), and multi-agent workflow development using CrewAI.

The project uses retail customer, order, and product datasets to perform data processing, analysis, and business reporting.

## 1. Development Environment

| Technology | Version / Details             |
| ---------- | ----------------------------- |
| Python     | 3.12.10                       |
| Git        | 2.50.0                        |
| Docker     | 29.9.2                        |
| CrewAI     | 1.15.32                       |
| Pandas     | Used for data manipulation    |
| NumPy      | Used for numerical operations |
| Matplotlib | Data visualization            |
| Seaborn    | Statistical visualization     |

### Environment Setup

A Python virtual environment was created to manage project dependencies.

Activate the environment in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Verify Python:

```powershell
python --version
```

Verify CrewAI:

```powershell
python -c "import crewai; print(crewai.__version__)"
```

## 2. Week 1 – Day 1: Environment Setup

### Objective

Set up and verify the development environment required for AI/ML internship tasks.

### Work Completed

- Configured the Python virtual environment.
- Installed and verified CrewAI.
- Checked the required development tools and dependencies.
- Executed the environment verification script successfully.

### Deliverable

- Working Python environment.
- Environment verification evidence.

## 3. Week 1 – Day 2: Data Manipulation Using Pandas

### Objective

Understand and perform data manipulation operations using Pandas DataFrames.

### Datasets

- Customers: 100 records and 7 columns.
- Orders: 1,000 records and 10 columns.
- Products: 70 records and 5 columns.

### Work Completed

- Loaded CSV datasets using Pandas.
- Explored DataFrame structures and data types.
- Filtered records based on quantity.
- Performed grouping and aggregation operations.
- Merged customer, order, and product datasets.
- Calculated order-value metrics.
- Created pivot tables for city and category analysis.
- Exported processed data into CSV and Parquet formats.

### Deliverables

- Data manipulation outputs.
- Processed CSV and Parquet files.
- Day 2 evidence screenshots.

## 4. Week 1 – Day 3: Data Loading, Cleaning and Inspection

### Objective

Clean and validate datasets to improve data quality.

### Work Completed

- Loaded customer, order, and product datasets.
- Handled inconsistent text values.
- Cleaned email and phone-number fields.
- Converted date columns into appropriate formats.
- Checked missing values and duplicate records.
- Validated relationships between customer, product, and order records.
- Used NumPy for numerical summaries.
- Created unit tests to verify data-cleaning operations.

### Testing

- Executed the Day 3 Python script.
- Ran unit tests successfully: 5 tests passed.

### Deliverables

- `src/project_task_day3.py`
- `tests/test_project_task_day3.py`
- Cleaned datasets under `data/processed/day3/`
- Day 3 evidence screenshots.

## 5. Week 1 – Day 4: Exploratory Data Analysis (EDA)

### Objective

Explore the processed retail dataset and identify useful business patterns.

### Dataset

The integrated retail dataset contains 1,000 records and 21 columns.

### Work Completed

- Explored dataset shape, columns, and data types.
- Checked missing values and duplicates.
- Converted date columns into appropriate formats.
- Performed statistical analysis.
- Analyzed order values by product category and city.
- Identified top-performing categories and occasions.
- Created visualizations to understand data distributions and patterns.

### Key Findings

- Total records analyzed: 1,000.
- Total quantity: 3,045.
- Total calculated order value: ₹3,520,984.
- Average calculated order value: ₹3,520.98.
- Highest calculated order value by city: Imphal.

### Deliverables

- `src/project_task_day4.py`
- `src/project_task_day4_eda.py`
- `data/processed/day4/crewai_full_data.csv`
- `docs/week1_day4_eda_narrative.md`
- Day 4 evidence screenshots.

## 6. Week 1 – Day 5: Multi-Agent System Using CrewAI

### Objective

Develop a sequential multi-agent workflow using CrewAI to analyze retail dataset metrics and generate a business report.

### Dataset

The workflow uses the processed Day 4 retail dataset containing 1,000 records and 21 columns.

### Three-Agent Architecture

**1. Retail Market Researcher**

- Identifies the leading product categories.
- Compares calculated order values across categories.
- Produces research findings.

**2. Retail Data Analyst**

- Calculates key business metrics.
- Analyzes total and average calculated order values.
- Identifies the top three cities.

**3. Business Report Writer**

- Uses the research and analysis outputs.
- Prepares a concise executive summary.
- Presents the findings in a readable report.

### Workflow Execution

The three agents execute sequentially:

Researcher → Analyst → Writer → Final Executive Report

### Execution Mode

This implementation uses a local deterministic mock LLM. It demonstrates CrewAI agent orchestration and task execution without external API calls; it is not a live LLM-powered analysis.

### Key Results

- Dataset records: 1,000.
- Total calculated order value: ₹3,520,984.
- Average calculated order value: ₹3,520.98.
- Total quantity: 3,045.
- Leading product categories: Colors, Soft Toys, and Sweets.
- Top city by calculated order value: Imphal.

### Generated Outputs

- `results/week1_results.csv` – Contains the outputs from all three agents.
- `results/week1_report.md` – Contains the final executive summary.

### Run the Day 5 Workflow

```powershell
python src/project_task_day5.py
```

### Evidence

- `docs/evidence/day5/day5_01_researcher.png`
- `docs/evidence/day5/day5_02_analyst.png`
- `docs/evidence/day5/day5_03_writer.png`
- `docs/evidence/day5/day5_04_final_report.png`

## 7. Project Structure

```text
cynaris-internship-Salma/
│
├── data/
│   ├── customers.csv
│   ├── orders.csv
│   ├── products.csv
│   └── processed/
│       ├── day3/
│       └── day4/
│
├── src/
│   ├── project_task_day3.py
│   ├── project_task_day4.py
│   ├── project_task_day4_eda.py
│   └── project_task_day5.py
│
├── tests/
│   └── test_project_task_day3.py
│
├── results/
│   ├── week1_results.csv
│   └── week1_report.md
│
├── docs/
│   ├── evidence/
│   │   ├── day4_eda/
│   │   └── day5/
│   └── week1_day4_eda_narrative.md
│
├── .gitignore
└── README.md
```

_Note: This is a summary of the main project files and directories._

## 8. Important Calculation Note

Calculated order value is derived using:

`Order Value = Quantity × Unit Price`

It is an analytical calculation based on the available dataset and should not be interpreted as verified actual revenue. Discounts, taxes, and shipping charges are not included in this calculation.

## 9. Skills Practiced

- Python programming
- Pandas and NumPy
- Data loading and cleaning
- Data validation and unit testing
- Data manipulation and aggregation
- Exploratory Data Analysis
- Matplotlib and Seaborn
- CrewAI multi-agent architecture
- Sequential task execution
- Git and GitHub version control
- Technical documentation and evidence preparation

## 10. Conclusion

During Week 1, I worked on data processing, cleaning, validation, exploratory analysis, and multi-agent workflow development. These tasks helped me understand how raw datasets can be transformed into meaningful analytical outputs and structured business reports.

**Repository:** `salmawithai/cynaris-internship-Salma`

**Branch:** `feat/aiml-W1-salma`
