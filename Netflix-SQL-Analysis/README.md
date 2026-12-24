# Netflix Shows & Movies — SQL Data Analysis

SQL (PostgreSQL) analysis of 5,850 Netflix movies and TV shows: ratings, genres, age certifications and release decades.

## Dataset

[Netflix TV Shows and Movies](https://www.kaggle.com/datasets/victorsoeiro/netflix-tv-shows-and-movies) on Kaggle (listings as of July 2022). Only `titles.csv` is used.
5,850 titles, of which 5,368 have an IMDb score. The data file is not included in this repository.

## Project Structure

```text
sql/01_load_and_clean.sql    Create tables, load the CSV, clean it
sql/02_analysis.sql          Analysis queries
sql/03_export_results.sql    Save results as CSV files
results/                     Query results
```

## Run

1. Install PostgreSQL.
2. Download `titles.csv` from Kaggle into a folder named `data/` inside this project.
3. From the project folder:

```bash
createdb netflix
psql -d netflix -f sql/01_load_and_clean.sql
psql -d netflix -f sql/02_analysis.sql
psql -d netflix -f sql/03_export_results.sql
```

## Findings

- **Movies vs shows:** 64% movies (3,744) and 36% shows (2,106). Shows average a higher IMDb score (6.98 vs 6.25).
- **Top rated** (10,000+ votes): Breaking Bad (9.5), then Avatar: The Last Airbender and Our Planet (9.3). All of the top 10 are shows.
- **Lowest rated** (10,000+ votes): Nothing to Lose (2.3), 365 Days: This Day and Cosmic Sin (2.5).
- **Decades:** 3,304 titles were released in the 2010s. Average score is lower for 2020s releases (6.29) than for 2010s releases (6.58).
- **Genres:** drama (2,968), comedy (2,325) and thriller (1,228) are the most common. A title can have several genres.
- **Certifications:** TV-14 shows have the highest average (7.22). Among certified movies, PG-13 is highest (6.43).

Older decades have very few titles, so their averages are not reliable.

## Skills Used

Data cleaning, filtering, `GROUP BY` aggregation, conditional counts, window functions, common table expressions and splitting multi-value text fields.

## Author

**Barinder Singh**
