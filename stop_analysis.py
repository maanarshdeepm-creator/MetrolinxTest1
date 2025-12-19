import pandas as pd
import matplotlib.pyplot as plt
from .utils_time import gtfs_time_to_seconds

def add_arrival_seconds(stop_times: pd.DataFrame) -> pd.DataFrame:
    st = stop_times.copy()
    st["arrival_sec"] = st["arrival_time"].apply(gtfs_time_to_seconds)
    return st

def top_stops_peak_hours(
    stop_times_with_sec: pd.DataFrame,
    stops: pd.DataFrame,
    start_h: int = 7,
    end_h: int = 9,
    top_n: int = 5
) -> pd.DataFrame:
    start_sec = start_h * 3600
    end_sec = end_h * 3600

    peak = stop_times_with_sec[
        (stop_times_with_sec["arrival_sec"] >= start_sec) &
        (stop_times_with_sec["arrival_sec"] <= end_sec)
    ]

    top = peak.groupby("stop_id").size().reset_index(name="arrival_count")
    top = top.sort_values("arrival_count", ascending=False).head(top_n)

    # add stop names for nicer output
    top = top.merge(stops[["stop_id", "stop_name"]], on="stop_id", how="left")
    return top

def plot_arrival_histogram(stop_times_with_sec: pd.DataFrame, output_path):
    plt.figure()
    plt.hist(stop_times_with_sec["arrival_sec"], bins=50)
    plt.title("Distribution of Stop Arrivals (All Day)")
    plt.xlabel("Seconds since midnight")
    plt.ylabel("Arrivals")
    plt.savefig(output_path)
    plt.close()