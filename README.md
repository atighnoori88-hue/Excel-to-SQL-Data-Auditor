# Excel to SQL Data Auditor

A practical Python utility designed to clean messy spreadsheet exports, validate records, load structured data into a relational SQLite database, and generate executive summary reports.

## Overview

In day-to-day business operations, raw Excel exports often contain duplicate entries, trailing whitespace, and incomplete rows. This project automates the full cleanup and reporting workflow:

1. **Data Cleaning (`Pandas`)**: Removes incomplete rows, trims extra spaces from product names, eliminates duplicate order IDs, and calculates row-level totals.
2. **Relational Storage (`SQLite`)**: Builds a normalized two-table database (`clients` and `orders`) linked via foreign keys.
3. **Analytical Reporting (`SQL` + `Excel`)**: Runs `INNER JOIN` and `GROUP BY` queries to aggregate revenue per client and exports a clean summary spreadsheet.

## Project Files

* `generate_sample.py`: Creates a realistic `raw_orders.xlsx` file containing intentional duplicates, missing values, and unformatted strings for testing.
* `data_auditor.py`: Main script that processes the raw file, populates `sales_audit.db`, and outputs `clean_summary_report.xlsx`.

## How to Run

1. Install required dependencies:
   ```bash
   pip install pandas openpyxl
   ```

2. Generate the sample input spreadsheet:
   ```bash
   python generate_sample.py
   ```

3. Run the data audit and reporting script:
   ```bash
   python data_auditor.py
   ```

## Example Output

```text
Audit complete. Summary saved to 'clean_summary_report.xlsx'.

--- Revenue Summary by Client ---
           Client Country  Total_Orders  Items_Purchased  Total_Revenue
   NorthStar Tech     USA             3                5         1845.0
Maple Leaf Supply  Canada             1                3          630.0
  Brighton Retail      UK             2                9          285.0
```
بااحتیاط از کد استفاده کنید.
