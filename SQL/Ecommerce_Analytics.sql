# ============================================================
# PROJECT 1: E-COMMERCE SALES & CUSTOMER ANALYTICS
# SQL BUSINESS ANALYSIS
# Database: ecommerce_analytics
# Table: superstore
# ============================================================


-- ============================================================
-- SECTION 1: DATABASE & DATA VALIDATION
-- ============================================================

USE ecommerce_analytics;

-- 1. Check available tables
SHOW TABLES;

-- 2. Check table structure
DESCRIBE superstore;

-- 3. Verify total records
SELECT COUNT(*) AS total_records
FROM superstore;

-- 4. Check current database and record count
SELECT
    DATABASE() AS current_database,
    COUNT(*) AS total_records
FROM superstore;

-- 5. Preview first 10 records
SELECT *
FROM superstore
LIMIT 10;

-- 6. View important business columns
SELECT
    order_id,
    order_date,
    customer_name,
    category,
    sales,
    quantity,
    profit
FROM superstore
LIMIT 10;


-- ============================================================
-- SECTION 2: OVERALL BUSINESS KPIs
-- ============================================================

-- 7. Overall business performance
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    SUM(quantity) AS total_quantity
FROM superstore;

-- 8. Average sales per record
SELECT ROUND(AVG(sales), 2) AS average_sales
FROM superstore;

-- 9. Highest sale
SELECT MAX(sales) AS highest_sale
FROM superstore;

-- 10. Lowest sale
SELECT MIN(sales) AS lowest_sale
FROM superstore;


-- ============================================================
-- SECTION 3: CATEGORY & REGION ANALYSIS
-- ============================================================

-- 11. Category-wise performance
SELECT
    category,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    SUM(quantity) AS total_quantity
FROM superstore
GROUP BY category
ORDER BY total_sales DESC;

-- 12. Region-wise performance
SELECT
    region,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    SUM(quantity) AS total_quantity
FROM superstore
GROUP BY region
ORDER BY total_sales DESC;

-- 13. Subcategory profitability
SELECT
    sub_category,
    SUM(quantity) AS total_quantity,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin
FROM superstore
GROUP BY sub_category
ORDER BY total_profit ASC;


-- ============================================================
-- SECTION 4: CUSTOMER ANALYSIS
-- ============================================================

-- 14. Top 10 customers by sales
SELECT
    customer_id,
    customer_name,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM superstore
GROUP BY customer_id, customer_name
ORDER BY total_sales DESC
LIMIT 10;

-- 15. Customer segment performance
SELECT
    segment,
    COUNT(DISTINCT customer_id) AS total_customers,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin
FROM superstore
GROUP BY segment
ORDER BY total_sales DESC;


-- ============================================================
-- SECTION 5: PRODUCT ANALYSIS
-- ============================================================

-- 16. Top 10 products by sales
SELECT
    product_id,
    product_name,
    SUM(quantity) AS total_quantity,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM superstore
GROUP BY product_id, product_name
ORDER BY total_sales DESC
LIMIT 10;

-- 17. Top 10 loss-making products
SELECT
    product_id,
    product_name,
    SUM(quantity) AS total_quantity,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM superstore
GROUP BY product_id, product_name
HAVING SUM(profit) < 0
ORDER BY total_profit ASC
LIMIT 10;

-- 18. Identify loss-making records
SELECT *
FROM superstore
WHERE profit < 0
LIMIT 20;

-- 19. High-value sales records
SELECT *
FROM superstore
WHERE sales > 500
ORDER BY sales DESC;


-- ============================================================
-- SECTION 6: SHIPPING & DISCOUNT ANALYSIS
-- ============================================================

-- 20. Shipping mode performance
SELECT
    ship_mode,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    SUM(quantity) AS total_quantity
FROM superstore
GROUP BY ship_mode
ORDER BY total_sales DESC;

-- 21. Discount impact analysis
SELECT
    CASE
        WHEN discount = 0 THEN 'No Discount'
        WHEN discount <= 0.20 THEN 'Low Discount'
        WHEN discount <= 0.50 THEN 'Medium Discount'
        ELSE 'High Discount'
    END AS discount_level,
    COUNT(*) AS total_records,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin
FROM superstore
GROUP BY discount_level
ORDER BY total_sales DESC;

-- 22. Profit by individual discount rate
SELECT
    discount,
    COUNT(*) AS total_records,
    ROUND(AVG(profit), 2) AS average_profit
FROM superstore
GROUP BY discount
ORDER BY discount;


-- ============================================================
-- SECTION 7: TIME-BASED ANALYSIS
-- ============================================================

-- 23. Monthly sales, profit and order trend
SELECT
    DATE_FORMAT(order_date, '%Y-%m') AS order_month,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM superstore
GROUP BY DATE_FORMAT(order_date, '%Y-%m')
ORDER BY order_month;

-- 24. Year-wise business performance
SELECT
    YEAR(order_date) AS order_year,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin
FROM superstore
GROUP BY YEAR(order_date)
ORDER BY order_year;

-- 25. Monthly sales and profit with separate year/month columns
SELECT
    YEAR(order_date) AS order_year,
    MONTH(order_date) AS order_month,
    MONTHNAME(order_date) AS month_name,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS monthly_sales,
    ROUND(SUM(profit), 2) AS monthly_profit
FROM superstore
GROUP BY
    YEAR(order_date),
    MONTH(order_date),
    MONTHNAME(order_date)
ORDER BY
    order_year,
    order_month;


-- ============================================================
-- SECTION 8: STATE-WISE ANALYSIS
-- ============================================================

-- 26. Top 10 states by sales
SELECT
    state,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin
FROM superstore
GROUP BY state
ORDER BY total_sales DESC
LIMIT 10;


-- ============================================================
-- END OF PROJECT 1: SQL BUSINESS ANALYSIS
-- ============================================================