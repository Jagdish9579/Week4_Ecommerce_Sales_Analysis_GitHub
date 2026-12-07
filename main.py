"""
E-Commerce Sales Data Analysis
Pipeline: load -> validate -> clean -> analyze -> visualize -> report
Run: python main.py
"""
from pathlib import Path
import sys
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "sales_data.csv"
OUTPUT_DIR = BASE_DIR / "visualizations"
REPORT_DIR = BASE_DIR / "report"

REQUIRED_COLUMNS = {"Date", "Category", "Product", "Quantity", "Unit_Price"}

def load_data(file_path):
    """Load CSV data and handle missing/unavailable files."""
    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")
    data = pd.read_csv(file_path)
    if data.empty:
        raise ValueError("Dataset is empty.")
    missing = REQUIRED_COLUMNS - set(data.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    return data

def clean_data(data):
    """Convert types, remove invalid rows/duplicates and calculate revenue."""
    data = data.copy()
    data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
    data["Quantity"] = pd.to_numeric(data["Quantity"], errors="coerce")
    data["Unit_Price"] = pd.to_numeric(data["Unit_Price"], errors="coerce")
    data = data.dropna(subset=["Date", "Category", "Product", "Quantity", "Unit_Price"])
    data = data[(data["Quantity"] > 0) & (data["Unit_Price"] >= 0)]
    data = data.drop_duplicates()
    data["Revenue"] = data["Quantity"] * data["Unit_Price"]
    data["Month"] = data["Date"].dt.to_period("M").astype(str)
    return data

def analyze_data(data):
    """Calculate key sales performance summaries."""
    if data.empty:
        raise ValueError("No valid records available after cleaning.")
    total_revenue = data["Revenue"].sum()
    total_units = data["Quantity"].sum()
    average_order_value = data["Revenue"].mean()
    category_sales = data.groupby("Category")["Revenue"].sum().sort_values(ascending=False)
    monthly_sales = data.groupby("Month")["Revenue"].sum().sort_index()
    return total_revenue, total_units, average_order_value, category_sales, monthly_sales

def create_visualizations(data, category_sales, monthly_sales):
    """Create bar, line and pie charts and save them as PNG files."""
    OUTPUT_DIR.mkdir(exist_ok=True)
    plt.figure(figsize=(8, 5))
    category_sales.plot(kind="bar")
    plt.title("Total Sales by Product Category")
    plt.xlabel("Product Category")
    plt.ylabel("Revenue (INR)")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "sales_by_category.png", dpi=150)
    plt.close()

    plt.figure(figsize=(10, 5))
    monthly_sales.plot(kind="line", marker="o")
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue (INR)")
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "monthly_sales_trend.png", dpi=150)
    plt.close()

    plt.figure(figsize=(7, 7))
    category_sales.plot(kind="pie", autopct="%1.1f%%", startangle=90)
    plt.title("Revenue Distribution by Category")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "category_revenue_share.png", dpi=150)
    plt.close()

def save_summary(data, total_revenue, total_units, average_order_value,
                 category_sales, monthly_sales):
    REPORT_DIR.mkdir(exist_ok=True)
    data.to_csv(REPORT_DIR / "cleaned_sales_data.csv", index=False)
    summary = [
        "E-COMMERCE SALES ANALYSIS – SUMMARY",
        f"Records analyzed: {len(data)}",
        f"Total revenue: INR {total_revenue:,.2f}",
        f"Total units sold: {total_units:,.0f}",
        f"Average revenue per transaction row: INR {average_order_value:,.2f}",
        f"Top category: {category_sales.index[0]} (INR {category_sales.iloc[0]:,.2f})",
        f"Best sales month: {monthly_sales.idxmax()} (INR {monthly_sales.max():,.2f})",
        "",
        "Revenue by category:",
        category_sales.to_string(),
        "",
        "Monthly revenue:",
        monthly_sales.to_string(),
    ]
    (REPORT_DIR / "analysis_summary.txt").write_text("\\n".join(summary), encoding="utf-8")
    return summary

def main():
    try:
        raw_data = load_data(DATA_FILE)
        data = clean_data(raw_data)
        total_revenue, total_units, avg_value, category_sales, monthly_sales = analyze_data(data)
        create_visualizations(data, category_sales, monthly_sales)
        summary = save_summary(data, total_revenue, total_units, avg_value,
                               category_sales, monthly_sales)
        print("\\n".join(summary))
        print("\\nCharts saved in the visualizations folder.")
    except (FileNotFoundError, ValueError, pd.errors.ParserError) as error:
        print(f"Error: {error}")
        sys.exit(1)

if __name__ == "__main__":
    main()
