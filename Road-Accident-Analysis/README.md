# Road Accident Data Analysis

Which conditions are linked to a higher risk of death in a road crash? Cleaning with pandas, queries in SQL (SQLite) and a chart dashboard with matplotlib.

![Dashboard](dashboard.png)

## Data

`nassCDS` from the R package DAAG, via [Rdatasets](https://vincentarelbundock.github.io/Rdatasets/doc/DAAG/nassCDS.html): 26,217 sampled people in US police-reported crashes, 1997-2002 (source: NASS Crashworthiness Data System).
Each row is a person, not a crash. Rates use the `weight` column, so they estimate the national picture.

## Run

```bash
pip install -r requirements.txt
python analyze.py
```

The script downloads the data. To use a local copy: `python analyze.py nassCDS.csv`.

## Findings

| Condition | Estimated death rate |
| --- | --- |
| Speed change 55+ km/h vs 10-24 km/h | 17.12% vs 0.07% |
| No seatbelt vs belted | 1.68% vs 0.28% |
| Age 60+ vs 16-24 | 1.36% vs 0.34% |
| Non-frontal vs frontal impact | 0.72% vs 0.43% |

Yearly rates stayed between 0.46% and 0.61%.

## Limitations

- These are associations, not proof of cause. Factors such as speed and seatbelt use overlap.
- The data has no location, time of day, road or weather fields, and does not record crash causes.
- The data is old and covers only the US.

## Author

**Barinder Singh**
