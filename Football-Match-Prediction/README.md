# Football Match Prediction (English Premier League)

Predicts whether a team will win an EPL match, and checks whether recent form of **both** teams helps.

## Credit

This project is based on [Dataquest's football match prediction walkthrough](https://github.com/dataquestio/project-walkthroughs/tree/master/football_matches).
The idea, the data set, the data scraping and the first random forest model come from that walkthrough.
Their notebooks are not copied here; follow the link to see them.

## Added in this version

- Recent form of the opponent as model features
- A simple baseline ("always predict not a win")
- Logistic regression compared with random forest
- All models scored on the same test matches
- One script that runs from start to finish

## Run

```bash
git clone https://github.com/Barindersingh-iit/PROJECTS.git
cd PROJECTS/Football-Match-Prediction
pip install -r requirements.txt
python compare_models.py
```

The script downloads `matches.csv` from Dataquest's repository. To use a local copy, run `python compare_models.py matches.csv`.

## Results

Training: matches before 2022 (1002 rows). Test: matches from 2022 (268 rows).

| Model | Features | Accuracy | Precision (wins) |
| --- | --- | --- | --- |
| Baseline, always "not a win" | none | 0.601 | - |
| Random forest | match info | 0.578 | 0.450 |
| Random forest | + own form | 0.627 | 0.561 |
| Random forest | + own and opponent form | 0.601 | 0.500 |
| Logistic regression | match info | 0.601 | - (no wins predicted) |
| Logistic regression | + own form | 0.608 | 0.536 |
| Logistic regression | + own and opponent form | **0.642** | **0.617** |

## Limitations

- The best model beats the baseline by only about 4 percentage points on 268 rows, so the gain may be chance.
- Opponent form helped logistic regression but not random forest.
- Models were compared on the test matches themselves; a separate validation period would be fairer.
- Form is the average of each team's previous 3 matches in the data.

## Author

**Barinder Singh** (this version)
