# Textile Production & Quality Analytics Dashboard

## Project Overview
Textile Production & Quality Analytics is a data analytics project that analyzes textile weaving production and quality data. It helps understand production trends, rejection quantities, rejection rates, and fabric construction-wise quality performance.

The project uses Python, SQL, and Power BI to clean, analyze, and visualize textile production data.

## Objectives
- Analyze textile production across different months.
- Calculate total production and rejected pieces.
- Measure the overall and monthly rejection rate.
- Compare quality performance across fabric constructions.
- Create an interactive dashboard to support data-driven analysis.

## Dataset
- **Records:** 121,148 original records
- **Columns:** 18
- **Data:** Textile weaving production, fabric construction, production quantities, rejection quantities, and related fabric parameters.
- **Period:** January to September

Data cleaning included excluding summary rows and records with missing `Previous_pdn` values to avoid double counting and maintain consistency across Python and SQL analysis.

## Tools & Technologies
- **Python:** Pandas, Matplotlib
- **SQL:** SQLite, DB Browser for SQLite
- **Power BI:** Power Query, DAX, interactive dashboard
- **Data format:** CSV

## Project Workflow
1. Imported the textile dataset.
2. Cleaned the data and excluded summary rows.
3. Used SQL to calculate production and rejection metrics.
4. Used Python and Pandas for monthly and construction-wise analysis.
5. Created charts using Matplotlib.
6. Built an interactive Power BI dashboard with KPI cards, monthly trends, construction-wise comparisons, and a month slicer.

## Key Findings
- Total production: approximately **271.88 million**
- Total rejection: **652,338 pieces**
- Overall rejection rate: **0.24%**
- September had the highest production.
- August had the lowest production.
- May had the highest monthly rejection rate at approximately **0.43%**.
- Fabric construction `40x40/100x76` had the highest rejection rate among the analyzed constructions at **0.69%**.

## Project Structure
```text
Textile_Production_Analytics/
├── Dataset/
│   ├── textile_dataset.csv
│   ├── monthly_analysis.csv
│   └── construction_analysis.csv
├── PowerBI/
│   └── Textile_Production_Analytics.pbix
├── SQL/
│   └── textile_production.db
├── Python/
│   └── textile_analysis.py
├── Screenshots/
│   ├── monthly_production.png
│   ├── monthly_rejection_rate.png
│   └── construction_rejection_rate.png
└── README.md
```

## Conclusion
This project demonstrates practical data analytics skills, including data cleaning, SQL querying, Python-based analysis, and interactive dashboard development. It provides insights into textile production trends and quality performance using real-world production data.