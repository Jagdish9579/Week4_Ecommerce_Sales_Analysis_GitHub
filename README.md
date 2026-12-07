# Week4_Ecommerce_Sales_Analysis_GitHub
This project analyzes an e-commerce sales dataset to understand revenue, product-category performance and monthly sales trends. It uses Python, Pandas and Matplotlib.
## 2. Objectives
- Load and validate sales data from a CSV file.
- Clean missing, invalid and duplicate records.
- Calculate revenue and key performance measures.
- Visualize category performance and monthly trends.
- Produce a written summary and cleaned dataset.

## 3. Folder Structure
```text
Week4_Ecommerce_Sales_Analysis/
├── data/
│   └── sales_data.csv
├── visualizations/
│   ├── sales_by_category.png
│   ├── monthly_sales_trend.png
│   └── category_revenue_share.png
├── report/
│   ├── project_report.md
│   ├── analysis_summary.txt
│   └── cleaned_sales_data.csv
├── main.py
├── requirements.txt
└── README.md
```

## 4. Setup Instructions
1. Install Python 3.10 or later.
2. Open this folder in VS Code.
3. Create a virtual environment: `python -m venv .venv`
4. Activate it on Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
5. Install libraries: `pip install -r requirements.txt`
6. Run: `python main.py`

## 5. Dataset Description
The sample `sales_data.csv` contains Date, Category, Product, Quantity and Unit_Price. Revenue is calculated as Quantity multiplied by Unit_Price. Replace the sample data with your own dataset only if it has the required columns.

## 6. Analysis Workflow
1. Load CSV using Pandas.
2. Validate required columns and check for empty data.
3. Convert dates and numeric fields to correct data types.
4. Remove invalid and duplicate rows.
5. Calculate revenue, total units, category revenue and monthly revenue.
6. Create bar, line and pie charts using Matplotlib.
7. Save cleaned data and a text summary.

## 7. Error Handling and Validation
The program checks whether the file exists, whether it is empty, whether required columns are present, and whether usable records remain after cleaning. Invalid dates and numeric values are removed after conversion. Quantity must be positive and unit price cannot be negative.

## 8. Testing
See `report/project_report.md` for test cases and expected outcomes.

## 9. Limitations
The supplied CSV is a small educational sample, not a complete real-world store database. Revenue is not the same as profit because product cost, discounts, tax, shipping and returns are not included.


## 10. Screenshots
The `screenshots/` folder contains project documentation images:
- Project folder structure
- Dataset preview
- Python source code previews
- Successful execution output
- Bar, line and pie charts
- Project report and analysis summary previews

These are prepared project-documentation screenshots. For an authentic submission, you may additionally capture your own VS Code window after running the project on your computer.
