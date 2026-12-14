# Week 4 – Data Visualization & Capstone Project

This folder contains the practical files for the Week 4 tasks described in the assignment PDF:
- Clean and explore the dataset in Python.
- Analyze the data using SQL or Pandas.
- Visualize results using Excel and a BI tool (Power BI/Tableau).
- Prepare a final report with charts, findings and recommendations.

## Files included
- `Sample_data.xlsx` – supplied source workbook.
- `cleaned_sales_data.csv` – cleaned data for analysis and Power BI.
- `week4_analysis.py` – Python cleaning and analysis script.
- `week4_sales_analysis.sql` – MySQL table definition and analysis queries.
- `kpi_summary.csv`, `sales_by_country.csv`, `profit_by_product.csv`, `sales_by_segment.csv`, `sales_by_year.csv`, `discount_band_analysis.csv`, `monthly_sales.csv` – analysis outputs.
- `stakeholder_insights.md` – short stakeholder summary based on calculated results.
- `POWER_BI_dashboard_guide.md` – steps to build the required Power BI dashboard.
- `week4_explanation_report.pdf` – concise explanation report.

## Run the Python work
Install dependencies:
`pip install pandas openpyxl`
Run:
`python week4_analysis.py`

Run from this folder so the script can find `Sample_data.xlsx`.

## SQL
Import `cleaned_sales_data.csv` into MySQL Workbench using the Table Data Import Wizard. Then run `week4_sales_analysis.sql`. The script assumes the imported table is named `sales_data`.

## Power BI
Follow `POWER_BI_dashboard_guide.md`. Save your completed dashboard as `week4_sales_dashboard.pbix`.

## Important
The assignment PDF asks for a dashboard and a demo recording or PDF explanation report. The PDF explanation report is included. You still need to create and save the actual `.pbix` dashboard in Power BI Desktop, and record a demo if your instructor specifically requires a recording instead of the PDF report.
