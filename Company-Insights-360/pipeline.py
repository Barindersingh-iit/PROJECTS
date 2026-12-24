"""Clean the raw CSVs, load them into SQLite, calculate KPIs and draw a dashboard."""
import re
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).parent


def clean_employees(df):
    df = df.drop_duplicates(subset="employee_id").copy()
    df["region"] = df["region"].str.strip().str.title()
    # Fill a missing salary with the median of the same department
    median = df.groupby("department")["annual_salary"].transform("median")
    df["annual_salary"] = df["annual_salary"].fillna(median)
    return df


def clean_sales(df):
    return df.drop_duplicates(subset="sale_id").dropna(subset=["amount"])


def main():
    employees = clean_employees(pd.read_csv(HERE / "data" / "employees.csv"))
    sales = clean_sales(pd.read_csv(HERE / "data" / "sales.csv"))

    db = sqlite3.connect(HERE / "company.db")
    employees.to_sql("employees", db, index=False, if_exists="replace")
    sales.to_sql("sales", db, index=False, if_exists="replace")

    (HERE / "results").mkdir(exist_ok=True)
    results = {}
    parts = re.split(r"-- name: (\w+)\n", (HERE / "queries.sql").read_text())[1:]
    for name, sql in zip(parts[::2], parts[1::2]):
        results[name] = pd.read_sql(sql, db)
        results[name].to_csv(HERE / "results" / f"{name}.csv", index=False)
        print(f"\n{name}\n{results[name].to_string(index=False)}")
    db.close()

    dept, region, month = (results[k] for k in ("by_department", "sales_by_region", "sales_by_month"))
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    axes[0, 0].bar(dept["department"], dept["employees"])
    axes[0, 0].set_title("Employees by department")
    axes[0, 1].bar(dept["department"], dept["attrition_pct"])
    axes[0, 1].set_title("Attrition (%) by department")
    axes[1, 0].bar(region["region"], region["total_sales"] / 1e6)
    axes[1, 0].set_title("Sales by region (millions)")
    axes[1, 1].plot(month["month"].str[5:], month["total_sales"] / 1e6, marker="o")
    axes[1, 1].set_title("Sales by month, 2025 (millions)")
    axes[1, 1].set_ylim(bottom=0)
    fig.suptitle("Company Insights 360 (synthetic data)")
    fig.tight_layout()
    fig.savefig(HERE / "dashboard.png", dpi=120)


if __name__ == "__main__":
    main()
