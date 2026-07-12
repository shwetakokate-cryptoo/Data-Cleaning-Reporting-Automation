# Data Cleaning & Reporting Automation

## Project Overview

This project automates the process of cleaning, analyzing, visualizing, and reporting sales data using Python.

The automation pipeline handles common data quality issues such as missing values, duplicate records, inconsistent text formatting, and mixed date formats. It then generates business insights, visual summaries, and an automated Excel report.

## Objectives

- Automate repetitive data-cleaning tasks
- Handle missing and duplicate data
- Standardize inconsistent data formats
- Generate key business metrics automatically
- Create visual summaries and reports
- Improve reporting efficiency and reproducibility

## Key Features

- Automated CSV data loading
- Missing value handling
- Duplicate record removal
- Text standardization
- Mixed date format conversion
- Automated KPI calculation
- Category-wise sales analysis
- Region-wise sales analysis
- Automated chart generation
- Automated Excel report generation
- Complete workflow execution using a single Python command

## Project Workflow

1. Load the raw sales dataset
2. Detect and remove duplicate records
3. Handle missing values
4. Standardize inconsistent text values
5. Convert mixed date formats
6. Save the cleaned dataset
7. Calculate key performance indicators
8. Analyze sales by category and region
9. Generate visual summaries
10. Export an automated Excel report

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- OpenPyXL
- Visual Studio Code
- Git & GitHub

## Project Structure

```text
Data-Cleaning-Reporting-Automation/
├── data/
│   ├── raw_data.csv
│   └── cleaned_data.csv
├── images/
│   ├── sales_by_category.png
│   ├── sales_by_region.png
│   └── sales_trend.png
├── reports/
│   └── automated_report.xlsx
├── src/
│   ├── data_analysis.py
│   ├── data_cleaning.py
│   ├── generate_report.py
│   └── visualization.py
├── .gitignore
├── main.py
├── README.md
└── requirements.txt