
# Expense Report Automation with Charts

## Description

A Python project that automatically analyzes monthly expenses
from a CSV file and generates reports and charts.

## Technologies Used

- Python
- Pandas
- Matplotlib
- CSV

## Input Website

This project uses a locally created sample CSV file.
No website scraping is required.

## CSV Format

The input CSV must contain four columns:

| Column | Description |
|---|---|
| date | Expense date (YYYY-MM-DD) |
| category | Expense category |
| amount | Expense amount |
| note | Expense description |

## Sample Data

File: expenses.csv

- Total input rows: 47
- Valid expense records: 45
- Skipped records: 2
- Months covered: October, November and December 2026

## Features

- Reads expense data using Pandas
- Removes missing and negative amounts
- Reports skipped records
- Calculates monthly spending
- Calculates category totals
- Finds the three largest expenses each month
- Creates a category bar chart
- Creates a monthly spending line chart
- Automatically generates a text summary
- Accepts the input CSV filename as a command-line argument

## Installation

Install required libraries:

pip install -r requirements.txt

## How to Run

python expense_report.py expenses.csv

You can also use another CSV file with the same format:

python expense_report.py my_expenses.csv

## Generated Files

1. category_totals.png
2. monthly_spending.png
3. expense_summary.txt

## Project Files

- expense_report.py
- expenses.csv
- category_totals.png
- monthly_spending.png
- expense_summary.txt
- requirements.txt
- README.md

## Repeatability

Running the program twice with the same input CSV
overwrites the previous reports and charts with the
same calculated results.
