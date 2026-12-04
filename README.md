# Retail Sales Analysis (India, 2022-2025)

*Tools:* Python (Pandas) · SQL (SQLite) · Interactive dashboard (HTML/Chart.js) · Tableau Public
*Live dashboard:* https://gedithottijayakrishna2004-cloud.github.io/Retail_sales_project/retail_dashboard.html

## 1. Business problem
How fast is the company growing, which regions and products make money, and are discounts hurting profit?

## 2. Data
9,120 order lines of synthetic practice data modelled on the Sample Superstore dataset (sales, profit, discount, region, category, customer). The same steps work on the real Superstore file from Kaggle.

## 3. Data cleaning (02_clean_data.py)
•⁠  ⁠Removed 120 duplicate orders
•⁠  ⁠Fixed mixed date formats (YYYY-MM-DD and DD/MM/YYYY)
•⁠  ⁠Filled 150 blank Regions using State
•⁠  ⁠Dropped 60 rows with blank Sales
•⁠  ⁠Trimmed spaces and fixed text case in names and segments
•⁠  ⁠Added Year, Month, Delivery Days, Profit Margin % and Discount Band
•⁠  ⁠Result: 9,120 rows became 8,940 clean rows

## 4. Key findings (03_analysis.sql)
•⁠  ⁠Sales Rs 51.1 Cr, profit Rs 5.4 Cr, margin 10.6%, 800 customers
•⁠  ⁠Growth is slowing: +20.3% (2023), +19.0% (2024), +13.4% (2025)
•⁠  ⁠November and December are the peak months
•⁠  ⁠South has the highest sales; North has the best margin (12.0%); East is weakest (9.2%)
•⁠  ⁠Machines (-Rs 26.3 L) and Tables (-Rs 17.8 L) lose money; Copiers earn the most profit
•⁠  ⁠Discount vs margin: 0% = 17.2%, 1-20% = 9.4%, 21-30% = 0.6%, above 30% = -6.3%

## 5. Recommendations
1.⁠ ⁠Cap discounts at 20%, especially on Machines and Tables
2.⁠ ⁠Stock up and run campaigns for Oct-Dec
3.⁠ ⁠Review pricing of Machines and Tables
4.⁠ ⁠Improve the East region with targeted marketing
5.⁠ ⁠Reward the top 10 customers with loyalty offers

## 6. Limitations
Data is synthetic for learning. No cost, returns or competitor data.

## 7. How to run
Install once: ⁠ pip3 install pandas numpy ⁠
1.⁠ ⁠⁠ python3 01_generate_raw_data.py ⁠ creates the raw data
2.⁠ ⁠⁠ python3 02_clean_data.py ⁠ cleans it and builds retail.db
3.⁠ ⁠⁠ sqlite3 retail.db < 03_analysis.sql ⁠ runs the analysis

## 8. Files
•⁠  ⁠01_generate_raw_data.py: creates the messy raw dataset
•⁠  ⁠02_clean_data.py: cleaning and loading into SQLite
•⁠  ⁠03_analysis.sql: 10 business queries
•⁠  ⁠retail_dashboard.html: interactive dashboard with filters
•⁠  ⁠data/: raw and clean CSV files
