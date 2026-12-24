"""Road crash analysis: clean with pandas, query with SQLite, chart with matplotlib.

Usage: python analyze.py [path/to/nassCDS.csv]
"""
import sqlite3
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

URL = "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/DAAG/nassCDS.csv"
HERE = Path(__file__).parent
SPEEDS = ["1-9km/h", "10-24", "25-39", "40-54", "55+"]


def clean(source):
    df = pd.read_csv(source)
    df = df.drop(columns=["rownames"], errors="ignore")
    df = df.rename(columns={"ageOFocc": "age", "yearacc": "year", "dvcat": "speed",
                            "occRole": "role", "injSeverity": "injury_code"})
    df["died"] = (df["dead"] == "dead").astype(int)
    df["age_group"] = pd.cut(df["age"], [15, 24, 39, 59, 200],
                             labels=["16-24", "25-39", "40-59", "60+"]).astype(str)
    df["impact"] = df["frontal"].map({1: "Frontal", 0: "Not frontal"})
    return df.dropna(subset=["weight", "speed"])


def query(title_column):
    # weight = number of real-world cases each sampled row represents
    return f"""
        SELECT {title_column} AS category,
               COUNT(*) AS sampled_people,
               ROUND(SUM(weight)) AS estimated_people,
               ROUND(100.0 * SUM(died * weight) / SUM(weight), 3) AS death_rate_pct
        FROM crashes
        GROUP BY {title_column}
        ORDER BY {title_column}"""


def main():
    df = clean(sys.argv[1] if len(sys.argv) > 1 else URL)
    db = sqlite3.connect(":memory:")
    df.to_sql("crashes", db, index=False)
    (HERE / "results").mkdir(exist_ok=True)

    views = {"year": "Crash year", "speed": "Impact speed change", "seatbelt": "Seatbelt",
             "age_group": "Age group", "impact": "Impact direction", "role": "Occupant role"}
    fig, axes = plt.subplots(3, 2, figsize=(12, 11))
    for ax, (column, label) in zip(axes.flat, views.items()):
        result = pd.read_sql(query(column), db)
        if column == "speed":
            result = result.set_index("category").loc[SPEEDS].reset_index()
        result.to_csv(HERE / "results" / f"by_{column}.csv", index=False)
        print(f"\n{label}\n{result.to_string(index=False)}")
        ax.bar(result["category"].astype(str), result["death_rate_pct"], color="#2a6fbb")
        ax.set_title(f"Death rate (%) by {label.lower()}")
    fig.suptitle("Road crash dashboard: US police-reported crashes, 1997-2002")
    fig.tight_layout()
    fig.savefig(HERE / "dashboard.png", dpi=120)
    print(f"\nRows analysed: {len(df)}, deaths in sample: {df['died'].sum()}")


if __name__ == "__main__":
    main()
