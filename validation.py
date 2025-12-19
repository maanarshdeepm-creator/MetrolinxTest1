import pandas as pd

def basic_quality_report(df: pd.DataFrame) -> dict:
    return {
        "rows": int(len(df)),
        "missing_cells": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum())
    }

def clean_stop_times(stop_times: pd.DataFrame) -> pd.DataFrame:
    # Remove exact duplicates
    stop_times = stop_times.drop_duplicates()

    # Keep only rows that can support arrival-based analysis
    stop_times = stop_times.dropna(subset=["arrival_time"])

    return stop_times