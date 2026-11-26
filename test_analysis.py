from pathlib import Path

import pandas as pd

from analysis import 정제


DATA_DIR = Path(__file__).resolve().parent
SCORES_DF = pd.read_csv(DATA_DIR / "scores_2026.csv")
MINI_DF = pd.read_csv(DATA_DIR / "mini.csv")


def test_scores_csv_has_100_cleaned_rows():
    assert len(정제(SCORES_DF)) == 100


def test_cleaned_classes_are_1반_and_2반():
    assert set(정제(SCORES_DF)["반"].unique()) == {"1반", "2반"}


def test_grouped_score_sum_matches_total():
    cleaned_df = 정제(SCORES_DF)
    grouped_sum = cleaned_df.groupby("반")["점수"].sum().sum()

    assert grouped_sum == cleaned_df["점수"].sum()


def test_mini_csv_first_class_average_is_80():
    cleaned_df = 정제(MINI_DF)
    first_class_mean = cleaned_df.loc[cleaned_df["반"] == "1반", "점수"].mean()

    assert first_class_mean == 80.0