from pathlib import Path

from csv_profiler.core import clean_csv, profile_csv

SAMPLE = Path(__file__).parents[1] / "examples" / "sample.csv"


def test_profile_has_dtype_and_missing_counts():
    prof = profile_csv(SAMPLE)
    assert {"dtype", "missing", "missing_pct"} <= set(prof.columns)
    assert prof.loc["age", "missing"] == 2
    assert prof.loc["id", "missing"] == 1
    assert prof.loc["name", "dtype"] in ("object", "str")   # pandas 2 vs 3


def test_clean_drops_exact_duplicates():
    assert len(clean_csv(SAMPLE)) == 4          # 5 rows, one exact duplicate
    assert len(clean_csv(SAMPLE, drop_duplicates=False)) == 5
