-- Run in DB Browser for SQLite (free, Mac/Windows) or:  sqlite3 retail.db < 03_analysis.sql
.headers on
.mode column

-- Q1. Headline KPIs
SELECT ROUND(SUM(Sales)/1e7,2) AS sales_crore, ROUND(SUM(Profit)/1e7,2) AS profit_crore,
       ROUND(100.0*SUM(Profit)/SUM(Sales),1) AS margin_pct,
       COUNT(DISTINCT "Order ID") AS orders, COUNT(DISTINCT "Customer ID") AS customers
FROM sales;

-- Q2. Yearly sales and growth (window function LAG)
WITH y AS (SELECT Year, SUM(Sales) AS sales FROM sales GROUP BY Year)
SELECT Year, ROUND(sales/1e7,2) AS sales_crore,
       ROUND(100.0*(sales-LAG(sales) OVER (ORDER BY Year))/LAG(sales) OVER (ORDER BY Year),1) AS yoy_growth_pct
FROM y;

-- Q3. Seasonality: sales by calendar month
SELECT Month, ROUND(SUM(Sales)/1e5,1) AS sales_lakh FROM sales GROUP BY Month ORDER BY Month;

-- Q4. Region performance
SELECT Region, ROUND(SUM(Sales)/1e7,2) AS sales_crore, ROUND(SUM(Profit)/1e5,1) AS profit_lakh,
       ROUND(100.0*SUM(Profit)/SUM(Sales),1) AS margin_pct
FROM sales GROUP BY Region ORDER BY sales_crore DESC;

-- Q5. Category / sub-category profitability (find the losers)
SELECT Category, "Sub-Category", ROUND(SUM(Sales)/1e5,1) AS sales_lakh, ROUND(SUM(Profit)/1e5,1) AS profit_lakh,
       ROUND(100.0*SUM(Profit)/SUM(Sales),1) AS margin_pct
FROM sales GROUP BY Category, "Sub-Category" ORDER BY margin_pct;

-- Q6. Does discounting destroy profit?
SELECT "Discount Band", COUNT(*) AS lines, ROUND(SUM(Sales)/1e5,1) AS sales_lakh,
       ROUND(100.0*SUM(Profit)/SUM(Sales),1) AS margin_pct
FROM sales GROUP BY "Discount Band" ORDER BY MIN(Discount);

-- Q7. Discount x sub-category: where do high discounts cause losses?
SELECT "Sub-Category", ROUND(SUM(Profit)/1e5,1) AS loss_lakh, COUNT(*) AS lines
FROM sales WHERE Discount > 0.3 GROUP BY "Sub-Category" HAVING SUM(Profit) < 0 ORDER BY loss_lakh;

-- Q8. Top 10 customers by sales (RANK)
SELECT * FROM (
  SELECT "Customer Name", "Customer ID", ROUND(SUM(Sales)/1e5,1) AS sales_lakh,
         RANK() OVER (ORDER BY SUM(Sales) DESC) AS rnk
  FROM sales GROUP BY "Customer ID") WHERE rnk <= 10;

-- Q9. Segment view
SELECT Segment, COUNT(DISTINCT "Customer ID") AS customers, ROUND(SUM(Sales)/1e7,2) AS sales_crore,
       ROUND(100.0*SUM(Profit)/SUM(Sales),1) AS margin_pct FROM sales GROUP BY Segment;

-- Q10. Best region within each category (CTE + window)
WITH r AS (SELECT Category, Region, SUM(Profit) AS profit FROM sales GROUP BY Category, Region)
SELECT Category, Region, ROUND(profit/1e5,1) AS profit_lakh
FROM (SELECT *, RANK() OVER (PARTITION BY Category ORDER BY profit DESC) AS rk FROM r) WHERE rk = 1;
