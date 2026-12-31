from pathlib import Path
import pandas as pd


def test_tourism_csv_integrity():
    csv_files = list(Path("data").glob("*.csv"))
    assert csv_files, "Expected tourism dataset CSV under data/"
    df = pd.read_csv(csv_files[0])
    assert len(df) > 0
    assert df.columns.size >= 4
