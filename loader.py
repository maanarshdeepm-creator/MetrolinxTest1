import pandas as pd
from pathlib import Path

def load_table(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)

def load_required_gtfs(data_dir: Path) -> dict:
    """
    Loads only the tables required to answer the assignment questions.
    """
    return {
        "routes": load_table(data_dir / "routes.txt"),
        "trips": load_table(data_dir / "trips.txt"),
        "stops": load_table(data_dir / "stops.txt"),
        "stop_times": load_table(data_dir / "stop_times.txt"),
        "calendar_dates": load_table(data_dir / "calendar_dates.txt"),
        # Optional (nice for README/reporting):
        "feed_info": load_table(data_dir / "feed_info.txt") if (data_dir / "feed_info.txt").exists() else None,
        "agency": load_table(data_dir / "agency.txt") if (data_dir / "agency.txt").exists() else None,
    }