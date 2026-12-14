-- Week 4: Sales data analysis (MySQL)
-- Import cleaned_sales_data.csv into a table named sales_data first.
-- In MySQL Workbench: Schemas > your schema > Tables > Table Data Import Wizard.
-- Match the CSV headers to the columns below. Column names with spaces use backticks.

CREATE TABLE IF NOT EXISTS sales_data (
    Segment VARCHAR(50),
    Country VARCHAR(100),
    Product VARCHAR(100),
    `Discount Band` VARCHAR(30),
    `Units Sold` INT,
    `Manufacturing Price` DECIMAL(12,2),
    `Sale Price` DECIMAL(12,2),
    `Gross Sales` DECIMAL(14,2),
    Discounts DECIMAL(14,2),
    Sales DECIMAL(14,2),
    COGS DECIMAL(14,2),
    Profit DECIMAL(14,2),
    `Date` DATE,
    `Month Number` INT,
    `Month Name` VARCHAR(20),
    `Year` INT
);

-- 1. Overall business KPIs
SELECT
    COUNT(*) AS total_records,
    SUM(Sales) AS total_sales,
    SUM(Profit) AS total_profit,
    SUM(`Units Sold`) AS total_units_sold,
    AVG(Sales) AS average_sales
FROM sales_data;

-- 2. Sales by country
SELECT Country, SUM(Sales) AS total_sales
FROM sales_data
GROUP BY Country
ORDER BY total_sales DESC;

-- 3. Profit by product
SELECT Product, SUM(Profit) AS total_profit
FROM sales_data
GROUP BY Product
ORDER BY total_profit DESC;

-- 4. Sales by customer segment
SELECT Segment, SUM(Sales) AS total_sales
FROM sales_data
GROUP BY Segment
ORDER BY total_sales DESC;

-- 5. Year-wise sales
SELECT `Year`, SUM(Sales) AS total_sales
FROM sales_data
GROUP BY `Year`
ORDER BY `Year`;

-- 6. Discount band analysis
SELECT `Discount Band`,
       SUM(Sales) AS total_sales,
       SUM(Profit) AS total_profit,
       COUNT(*) AS record_count
FROM sales_data
GROUP BY `Discount Band`
ORDER BY total_sales DESC;

-- 7. Monthly sales trend
SELECT `Year`, `Month Number`, `Month Name`, SUM(Sales) AS total_sales
FROM sales_data
GROUP BY `Year`, `Month Number`, `Month Name`
ORDER BY `Year`, `Month Number`;
