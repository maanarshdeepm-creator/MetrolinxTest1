import pandas as pd

def trips_per_route_for_date(
    trips: pd.DataFrame,
    calendar_dates: pd.DataFrame,
    service_date: int
) -> pd.DataFrame:
    """
    service_date format in GTFS calendar_dates is typically YYYYMMDD as int.
    """
    valid_services = calendar_dates.loc[
        calendar_dates["date"] == service_date, "service_id"
    ]

    daily_trips = trips[trips["service_id"].isin(valid_services)]

    out = daily_trips.groupby("route_id").size().reset_index(name="trip_count")
    return out

def top_n_routes(trips_per_route: pd.DataFrame, n: int = 3) -> pd.DataFrame:
    return trips_per_route.sort_values("trip_count", ascending=False).head(n)