# Power BI Dashboard Build Guide – Week 4

Use `cleaned_sales_data.csv` as the Power BI data source.

## 1. Load data
1. Open Power BI Desktop.
2. Select **Get data > Text/CSV**.
3. Choose `cleaned_sales_data.csv`, then select **Load**.
4. Confirm `Date` is Date type; numeric sales, profit, units and price columns are numeric.

## 2. Create KPI cards
Create Card visuals for:
- Total Sales = `SUM(cleaned_sales_data[Sales])`
- Total Profit = `SUM(cleaned_sales_data[Profit])`
- Units Sold = `SUM(cleaned_sales_data[Units Sold])`
- Average Sales = `AVERAGE(cleaned_sales_data[Sales])`

## 3. Add charts
- Clustered bar: Country on Axis, Sales on Values.
- Clustered bar: Product on Axis, Profit on Values.
- Column chart: Segment on Axis, Sales on Values.
- Line chart: Date (or Year and Month) on Axis, Sales on Values.
- Donut chart: Discount Band on Legend, Sales on Values.

## 4. Add slicers
Add slicers for Year, Country, Product and Segment.

## 5. Format and verify
- Give the report a clear title: **Sales Performance Dashboard**.
- Format Sales and Profit as currency.
- Turn on data labels where they improve readability.
- Check that slicers filter all relevant visuals.
- Compare card totals with `kpi_summary.csv`.

## 6. Save and submit
Save the Power BI report as `week4_sales_dashboard.pbix`. The PBIX file must be saved from Power BI Desktop on your computer; this package includes the cleaned data and build instructions, not a prebuilt PBIX file.
