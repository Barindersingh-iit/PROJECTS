# Company Insights 360 — Data Analytics Dashboard

A pipeline that cleans HR and sales data with pandas, loads it into SQLite, calculates KPIs with SQL and draws a dashboard.

> **The data is synthetic.** It is randomly generated to demonstrate the pipeline. The numbers say nothing about any real company.

![Dashboard](dashboard.png)

## Pipeline

```text
generate_data.py  ->  data/*.csv (raw, with duplicates and missing values)
pipeline.py       ->  cleaning -> SQLite -> queries.sql -> results/*.csv + dashboard.png
```

## Run

```bash
pip install -r requirements.txt
python generate_data.py
python pipeline.py
```

## KPIs

- Headcount and attrition rate, overall and by department
- Average salary by department
- Total sales, by region and by month

## Cleaning Steps

- Remove duplicate employees and sales
- Fix spacing and capital letters in region names
- Fill missing salaries with the department median
- Drop sales with no amount

The CSV files in `results/` can also be loaded into Power BI.

## Author

**Barinder Singh**
