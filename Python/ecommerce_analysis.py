
import pandas as pd
import os

# ==========================================
# PROJECT 1: E-COMMERCE SALES ANALYTICS
# ==========================================

# 1. LOAD DATASET

file_path = r"C:\Users\Preethi M\Music\DATA ANALYST PROJECTS\PROJECT 1 - ECOMMERCE ANALYTICS\SQL\Superstore_Cleaned.csv"

df = pd.read_csv(file_path)

print("\n===== E-COMMERCE DATASET =====")
print("Dataset Shape:", df.shape)
print("\nFirst 5 Records:")
print(df.head().to_string(index=False))

# ==========================================
# 2. DATA CLEANING & VALIDATION
# ==========================================

df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="mixed", dayfirst=False
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="mixed", dayfirst=False
)

print("\n===== DATA TYPES =====")
print(df.dtypes)

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== DUPLICATE RECORDS =====")
print(df.duplicated().sum())

print("\nData Cleaning Check Completed!")

# ==========================================
# 3. OVERALL BUSINESS KPI ANALYSIS
# ==========================================

total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()
average_sales = df["Sales"].mean()

print("\n===== BUSINESS KPI REPORT =====")
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Quantity:", total_quantity)
print("Average Sales:", round(average_sales, 2))

# ==========================================
# 4. CATEGORY-WISE ANALYSIS
# ==========================================

category_analysis = df.groupby("Category").agg(
    total_orders=("Order ID", "nunique"),
    total_sales=("Sales", "sum"),
    total_profit=("Profit", "sum"),
    total_quantity=("Quantity", "sum")
).reset_index()

category_analysis[["total_sales", "total_profit"]] = (
    category_analysis[["total_sales", "total_profit"]].round(2)
)

print("\n===== CATEGORY-WISE ANALYSIS =====")
print(category_analysis.to_string(index=False))

# ==========================================
# 5. REGION-WISE ANALYSIS
# ==========================================

region_analysis = df.groupby("Region").agg(
    total_orders=("Order ID", "nunique"),
    total_sales=("Sales", "sum"),
    total_profit=("Profit", "sum"),
    total_quantity=("Quantity", "sum")
).reset_index()

region_analysis[["total_sales", "total_profit"]] = (
    region_analysis[["total_sales", "total_profit"]].round(2)
)

print("\n===== REGION-WISE ANALYSIS =====")
print(region_analysis.to_string(index=False))

# ==========================================
# 6. SEGMENT-WISE ANALYSIS
# ==========================================

segment_analysis = df.groupby("Segment").agg(
    total_customers=("Customer ID", "nunique"),
    total_orders=("Order ID", "nunique"),
    total_sales=("Sales", "sum"),
    total_profit=("Profit", "sum")
).reset_index()

segment_analysis["profit_margin"] = (
    segment_analysis["total_profit"] /
    segment_analysis["total_sales"] * 100
).round(2)

segment_analysis[["total_sales", "total_profit"]] = (
    segment_analysis[["total_sales", "total_profit"]].round(2)
)

print("\n===== SEGMENT-WISE ANALYSIS =====")
print(segment_analysis.to_string(index=False))

# ==========================================
# 7. TOP 10 CUSTOMERS ANALYSIS
# ==========================================

customer_analysis = df.groupby(
    ["Customer ID", "Customer Name"]
).agg(
    total_orders=("Order ID", "nunique"),
    total_sales=("Sales", "sum"),
    total_profit=("Profit", "sum")
).reset_index()

customer_analysis = customer_analysis.sort_values(
    by="total_sales", ascending=False
).head(10)

customer_analysis[["total_sales", "total_profit"]] = (
    customer_analysis[["total_sales", "total_profit"]].round(2)
)

print("\n===== TOP 10 CUSTOMERS =====")
print(customer_analysis.to_string(index=False))

# ==========================================
# 8. TOP 10 PRODUCTS ANALYSIS
# ==========================================

product_analysis = df.groupby("Product Name").agg(
    total_quantity=("Quantity", "sum"),
    total_sales=("Sales", "sum"),
    total_profit=("Profit", "sum")
).reset_index()

product_analysis = product_analysis.sort_values(
    by="total_sales", ascending=False
).head(10)

product_analysis[["total_sales", "total_profit"]] = (
    product_analysis[["total_sales", "total_profit"]].round(2)
)

print("\n===== TOP 10 PRODUCTS =====")
print(product_analysis.to_string(index=False))

# ==========================================
# 9. SHIPPING MODE ANALYSIS
# ==========================================

shipping_analysis = df.groupby("Ship Mode").agg(
    total_orders=("Order ID", "nunique"),
    total_sales=("Sales", "sum"),
    total_profit=("Profit", "sum"),
    total_quantity=("Quantity", "sum")
).reset_index()

shipping_analysis[["total_sales", "total_profit"]] = (
    shipping_analysis[["total_sales", "total_profit"]].round(2)
)

print("\n===== SHIPPING MODE ANALYSIS =====")
print(shipping_analysis.to_string(index=False))

# ==========================================
# 10. MONTHLY SALES & PROFIT ANALYSIS
# ==========================================

df["Year-Month"] = df["Order Date"].dt.to_period("M")

monthly_analysis = df.groupby("Year-Month").agg(
    total_orders=("Order ID", "nunique"),
    total_sales=("Sales", "sum"),
    total_profit=("Profit", "sum")
).reset_index()

monthly_analysis[["total_sales", "total_profit"]] = (
    monthly_analysis[["total_sales", "total_profit"]].round(2)
)

print("\n===== MONTHLY ANALYSIS =====")
print(monthly_analysis.to_string(index=False))

# ==========================================
# 11. YEAR-WISE ANALYSIS
# ==========================================

df["Year"] = df["Order Date"].dt.year

yearly_analysis = df.groupby("Year").agg(
    total_orders=("Order ID", "nunique"),
    total_sales=("Sales", "sum"),
    total_profit=("Profit", "sum"),
    total_quantity=("Quantity", "sum")
).reset_index()

yearly_analysis["profit_margin"] = (
    yearly_analysis["total_profit"] /
    yearly_analysis["total_sales"] * 100
).round(2)

yearly_analysis[["total_sales", "total_profit"]] = (
    yearly_analysis[["total_sales", "total_profit"]].round(2)
)

print("\n===== YEAR-WISE ANALYSIS =====")
print(yearly_analysis.to_string(index=False))

# ==========================================
# 12. SUBCATEGORY-WISE ANALYSIS
# ==========================================

subcategory_analysis = df.groupby("Sub-Category").agg(
    total_quantity=("Quantity", "sum"),
    total_sales=("Sales", "sum"),
    total_profit=("Profit", "sum")
).reset_index()

subcategory_analysis["profit_margin"] = (
    subcategory_analysis["total_profit"] /
    subcategory_analysis["total_sales"] * 100
).round(2)

subcategory_analysis[["total_sales", "total_profit"]] = (
    subcategory_analysis[["total_sales", "total_profit"]].round(2)
)

print("\n===== SUBCATEGORY-WISE ANALYSIS =====")
print(subcategory_analysis.to_string(index=False))

# ==========================================
# 13. DISCOUNT-WISE ANALYSIS
# ==========================================

def discount_category(discount):

    if discount == 0:
        return "No Discount"

    elif discount <= 0.20:
        return "Low Discount"

    elif discount <= 0.50:
        return "Medium Discount"

    else:
        return "High Discount"


df["Discount Category"] = df["Discount"].apply(discount_category)

discount_analysis = df.groupby("Discount Category").agg(
    total_records=("Order ID", "count"),
    total_sales=("Sales", "sum"),
    total_profit=("Profit", "sum")
).reset_index()

discount_analysis["profit_margin"] = (
    discount_analysis["total_profit"] /
    discount_analysis["total_sales"] * 100
).round(2)

discount_analysis[["total_sales", "total_profit"]] = (
    discount_analysis[["total_sales", "total_profit"]].round(2)
)

print("\n===== DISCOUNT-WISE ANALYSIS =====")
print(discount_analysis.to_string(index=False))

# ==========================================
# 14. TOP 10 STATES ANALYSIS
# ==========================================

state_analysis = df.groupby("State/Province").agg(
    total_orders=("Order ID", "nunique"),
    total_sales=("Sales", "sum"),
    total_profit=("Profit", "sum")
).reset_index()

state_analysis = state_analysis.sort_values(
    by="total_sales", ascending=False
).head(10)

state_analysis["profit_margin"] = (
    state_analysis["total_profit"] /
    state_analysis["total_sales"] * 100
).round(2)

state_analysis[["total_sales", "total_profit"]] = (
    state_analysis[["total_sales", "total_profit"]].round(2)
)

print("\n===== TOP 10 STATES =====")
print(state_analysis.to_string(index=False))

# ==========================================
# 15. TOP 10 LOSS-MAKING PRODUCTS
# ==========================================

loss_products = df.groupby("Product Name").agg(
    total_quantity=("Quantity", "sum"),
    total_sales=("Sales", "sum"),
    total_profit=("Profit", "sum")
).reset_index()

loss_products = loss_products[
    loss_products["total_profit"] < 0
]

loss_products = loss_products.sort_values(
    by="total_profit", ascending=True
).head(10)

loss_products[["total_sales", "total_profit"]] = (
    loss_products[["total_sales", "total_profit"]].round(2)
)

print("\n===== TOP 10 LOSS-MAKING PRODUCTS =====")
print(loss_products.to_string(index=False))

# ==========================================
# 16. FINAL PROJECT SUMMARY
# ==========================================

print("\n===== E-COMMERCE PROJECT SUMMARY =====")

print("Total Records:", len(df))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))

print("\nPython Analysis Completed Successfully!")
# ==========================================
# 17. EXPORT ANALYSIS REPORTS
# ==========================================

reports_path = r"C:\Users\Preethi M\Music\DATA ANALYST PROJECTS\PROJECT 1 - ECOMMERCE ANALYTICS\Python\Reports"

os.makedirs(reports_path, exist_ok=True)

category_analysis.to_csv(os.path.join(reports_path, "Category_Analysis.csv"), index=False)
region_analysis.to_csv(os.path.join(reports_path, "Region_Analysis.csv"), index=False)
segment_analysis.to_csv(os.path.join(reports_path, "Segment_Analysis.csv"), index=False)
customer_analysis.to_csv(os.path.join(reports_path, "Top_10_Customers.csv"), index=False)
product_analysis.to_csv(os.path.join(reports_path, "Top_10_Products.csv"), index=False)
shipping_analysis.to_csv(os.path.join(reports_path, "Shipping_Analysis.csv"), index=False)
monthly_analysis.to_csv(os.path.join(reports_path, "Monthly_Analysis.csv"), index=False)
yearly_analysis.to_csv(os.path.join(reports_path, "Yearly_Analysis.csv"), index=False)
subcategory_analysis.to_csv(os.path.join(reports_path, "Subcategory_Analysis.csv"), index=False)
discount_analysis.to_csv(os.path.join(reports_path, "Discount_Analysis.csv"), index=False)
state_analysis.to_csv(os.path.join(reports_path, "Top_10_States.csv"), index=False)
loss_products.to_csv(os.path.join(reports_path, "Loss_Making_Products.csv"), index=False)

print("\nAll Analysis Reports Exported Successfully!")