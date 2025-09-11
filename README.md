# Sales Dashboard: Data Analysis & Visualization

## Project Structure
```
sales_dashboard_project/
├─ data/
│  ├─ sales_data.csv
│  └─ sales_data.xlsx
├─ code/
│  └─ sales_analysis.py
├─ outputs/  (created after running the script)
├─ powerbi/
│  ├─ README_PowerBI_Instructions.md
│  ├─ measures.txt
│  ├─ theme.json
│  └─ layout.png
└─ README.md
```

## How to Run (Python)
1. Create a virtual environment (optional) and install deps:
   ```bash
   pip install pandas numpy matplotlib
   ```
2. Run the analysis:
   ```bash
   python code/sales_analysis.py
   ```
3. Find charts and CSV summaries in `outputs/`.

## KPIs Produced
- Total Sales, Total Profit, Average Order Value, Total Orders, Unique Customers
- Monthly Sales & Profit
- Sales by Region, by Category
- Top 10 Products & Customers

## Power BI
See `powerbi/README_PowerBI_Instructions.md` for step-by-step build and ready-to-paste DAX measures.
