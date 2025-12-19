import pandas as pd
from .utils_time import gtfs_time_to_seconds

def trip_durations_minutes(stop_times: pd.DataFrame) -> pd.DataFrame:
    st = stop_times.copy()
    st["arrival_sec"] = st["arrival_time"].apply(gtfs_time_to_seconds)

    d = st.groupby("trip_id")["arrival_sec"].agg(["min", "max"]).reset_index()
    d["duration_min"] = (d["max"] - d["min"]) / 60.0
    return d[["trip_id", "duration_min"]]

def avg_duration_per_route(trips: pd.DataFrame, trip_durations: pd.DataFrame) -> pd.DataFrame:
    merged = trips.merge(trip_durations, on="trip_id", how="inner")
    out = merged.groupby("route_id")["duration_min"].mean().reset_index(name="avg_duration_min")
    return out

def duration_outliers(avg_duration: pd.DataFrame) -> dict:
    hi = avg_duration["avg_duration_min"].quantile(0.95)
    lo = avg_duration["avg_duration_min"].quantile(0.05)

    return {
        "unusually_long": avg_duration[avg_duration["avg_duration_min"] >= hi].sort_values("avg_duration_min", ascending=False),
        "unusually_short": avg_duration[avg_duration["avg_duration_min"] <= lo].sort_values("avg_duration_min", ascending=True),
    }