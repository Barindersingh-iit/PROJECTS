"""Compare EPL win predictors, with and without recent form for both teams.

Starting point: Dataquest's football match walkthrough (see README.md).
Usage: python compare_models.py [path/to/matches.csv]
"""
import sys

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

DATA_URL = ("https://raw.githubusercontent.com/dataquestio/project-walkthroughs/"
            "master/football_matches/matches.csv")
SPLIT_DATE = "2022-01-01"
STATS = ["gf", "ga", "sh", "sot", "dist", "fk", "pk", "pkatt"]
# The "team" and "opponent" columns spell some club names differently
NAMES = {"Brighton and Hove Albion": "Brighton", "Manchester United": "Manchester Utd",
         "Newcastle United": "Newcastle Utd", "Tottenham Hotspur": "Tottenham",
         "West Ham United": "West Ham", "Wolverhampton Wanderers": "Wolves",
         "Sheffield United": "Sheffield Utd", "West Bromwich Albion": "West Brom",
         "Nottingham Forest": "Nott'ham Forest"}

BASIC = ["venue_code", "opp_code", "hour", "day_code"]
OWN = [f"{s}_rolling" for s in STATS]
OPPONENT = [f"opp_{s}_rolling" for s in STATS]


def load(source):
    df = pd.read_csv(source, index_col=0)
    df["date"] = pd.to_datetime(df["date"])
    df["team"] = df["team"].replace(NAMES)
    df = df.sort_values(["team", "date"]).reset_index(drop=True)

    df["target"] = (df["result"] == "W").astype(int)
    df["venue_code"] = df["venue"].astype("category").cat.codes
    df["opp_code"] = df["opponent"].astype("category").cat.codes
    df["hour"] = df["time"].str.split(":").str[0].astype(int)
    df["day_code"] = df["date"].dt.dayofweek

    # Average of the previous 3 matches; shift(1) keeps the current match out
    df[OWN] = df.groupby("team")[STATS].transform(lambda s: s.shift(1).rolling(3).mean())

    # The same averages, looked up for the opponent on the same date
    other = df[["date", "team"] + OWN].rename(
        columns={"team": "opponent", **dict(zip(OWN, OPPONENT))})
    df = df.merge(other, on=["date", "opponent"], how="left", validate="one_to_one")

    # Every model is scored on the same matches
    return df.dropna(subset=OWN + OPPONENT)


def main():
    df = load(sys.argv[1] if len(sys.argv) > 1 else DATA_URL)
    train = df[df["date"] < SPLIT_DATE]
    test = df[df["date"] >= SPLIT_DATE]
    print(f"Training matches: {len(train)}, test matches: {len(test)}\n")

    def report(name, preds):
        precision = precision_score(test["target"], preds, zero_division=0)
        print(f"{name:45} accuracy {accuracy_score(test['target'], preds):.3f}  "
              f"precision {precision:.3f}  wins predicted {int(sum(preds))}")

    report("Baseline: always 'not a win'", [0] * len(test))

    models = {
        "Random forest": RandomForestClassifier(
            n_estimators=50, min_samples_split=10, random_state=1),
        "Logistic regression": make_pipeline(
            StandardScaler(), LogisticRegression(max_iter=1000)),
    }
    feature_sets = {
        "match info": BASIC,
        "+ own form": BASIC + OWN,
        "+ own and opponent form": BASIC + OWN + OPPONENT,
    }
    for model_name, model in models.items():
        for set_name, features in feature_sets.items():
            model.fit(train[features], train["target"])
            report(f"{model_name}, {set_name}", model.predict(test[features]))


if __name__ == "__main__":
    main()
