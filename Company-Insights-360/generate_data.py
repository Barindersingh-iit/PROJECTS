"""Create SYNTHETIC company data (random, not from any real company).

A few problems are added on purpose so the cleaning step has work to do.
"""
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).parent / "data"
DEPARTMENTS = ["Sales", "Engineering", "HR", "Finance", "Marketing"]
REGIONS = ["North", "South", "East", "West"]


def main():
    rng = np.random.default_rng(42)
    DATA.mkdir(exist_ok=True)

    n = 300
    employees = pd.DataFrame({
        "employee_id": range(1, n + 1),
        "department": rng.choice(DEPARTMENTS, n, p=[0.35, 0.3, 0.08, 0.12, 0.15]),
        "region": rng.choice(REGIONS, n),
        "annual_salary": rng.integers(400, 2500, n) * 1000,
        "left_company": rng.choice(["Yes", "No"], n, p=[0.15, 0.85]),
    })
    employees.loc[rng.choice(n, 10, replace=False), "annual_salary"] = np.nan
    employees.loc[rng.choice(n, 15, replace=False), "region"] = " north "
    pd.concat([employees, employees.head(5)]).to_csv(DATA / "employees.csv", index=False)

    sellers = employees.loc[employees["department"] == "Sales", "employee_id"].to_numpy()
    m = 3000
    days = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, m), unit="D")
    sales = pd.DataFrame({
        "sale_id": range(1, m + 1),
        "date": days.strftime("%Y-%m-%d"),
        "employee_id": rng.choice(sellers, m),
        "amount": rng.gamma(2.0, 15000, m).round(2),
    })
    sales.loc[rng.choice(m, 20, replace=False), "amount"] = np.nan
    pd.concat([sales, sales.head(30)]).to_csv(DATA / "sales.csv", index=False)


if __name__ == "__main__":
    main()
