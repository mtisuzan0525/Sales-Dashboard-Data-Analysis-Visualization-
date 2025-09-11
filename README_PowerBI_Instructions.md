# Power BI Dashboard Build Instructions

This repo includes data and guidance to build a **Sales Dashboard** in Power BI Desktop.

## Files
- `../data/sales_data.xlsx` — Pivot- and BI-friendly dataset
- `theme.json` — Minimal theme you can import (View → Themes → Browse for themes)
- `layout.png` — Suggested layout wireframe (for reference)
- `measures.txt` — DAX measures to paste into a Measures table

## Steps
1. Open **Power BI Desktop** (Windows).
2. **Get Data → Excel →** select `sales_data.xlsx`, load the `Sales` sheet.
3. In **Model view**, ensure `Date` is set to Date data type; create a **Date table** (Modeling → New Table):
   ```DAX
   Date = CALENDAR(MIN(Sales[Date]), MAX(Sales[Date]))
   ```
4. Create relationships: `Sales[Date]` → `Date[Date]` (Many-to-One, Single).
5. Create a new table named **Measures** and paste the DAX from `measures.txt`.
6. Import the theme: **View → Themes → Browse** and select `theme.json`.
7. Build visuals (recommended):
   - **Cards**: Total Sales, Total Profit, AOV, Orders, Customers
   - **Line chart**: Sales by Month (Axis: Date[Month], Values: [Sales])
   - **Bar chart**: Sales by Region
   - **Bar chart**: Sales by Category
   - **Bar chart (Top N)**: Top 10 Products by Sales
   - **Table**: Top 10 Customers by Sales
   - **Slicers**: Category, Region, Year
8. Save as `.pbix` or export a `.pbit` template.

## Notes
- This package cannot include a prebuilt `.pbix` due to Power BI's proprietary format, but these instructions + theme let you recreate it quickly.
- If you prefer, you can import the CSV instead of XLSX and repeat the steps.
