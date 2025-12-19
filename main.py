from pathlib import Path

from src.loader import load_required_gtfs
from src.validation import basic_quality_report, clean_stop_times
from src.trip_analysis import trips_per_route_for_date, top_n_routes
from src.stop_analysis import add_arrival_seconds, top_stops_peak_hours, plot_arrival_histogram
from src.duration_analysis import trip_durations_minutes, avg_duration_per_route, duration_outliers

DATA_DIR = Path("data")
OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

def main():
    tables = load_required_gtfs(DATA_DIR)

    routes = tables["routes"]
    trips = tables["trips"]
    stops = tables["stops"]
    stop_times = tables["stop_times"]
    calendar_dates = tables["calendar_dates"]

    # 1) Data quality checks
    print("=== Data Quality Checks ===")
    for name, df in [("routes", routes), ("trips", trips), ("stops", stops), ("stop_times", stop_times), ("calendar_dates", calendar_dates)]:
        r = basic_quality_report(df)
        print(f"{name}: rows={r['rows']} missing_cells={r['missing_cells']} duplicate_rows={r['duplicate_rows']}")

    # Clean stop_times for time-based analysis
    stop_times = clean_stop_times(stop_times)

    # Choose a "given day" (pick the first available date unless you hardcode)
    service_date = int(calendar_dates["date"].iloc[0])
    print(f"\nUsing service_date={service_date}")

    # 2) Trip analysis
    tpr = trips_per_route_for_date(trips, calendar_dates, service_date)
    tpr.to_csv(OUTPUT_DIR / "trips_per_route.csv", index=False)

    top3 = top_n_routes(tpr, 3)
    top3.to_csv(OUTPUT_DIR / "top_routes.csv", index=False)

    # Add route names to top3 for nicer output
    top3_named = top3.merge(routes[["route_id", "route_short_name", "route_long_name"]], on="route_id", how="left")
    top3_named.to_csv(OUTPUT_DIR / "top_routes_named.csv", index=False)

    # 3) Stop frequency
    st_sec = add_arrival_seconds(stop_times)
    peak_top5 = top_stops_peak_hours(st_sec, stops, 7, 9, 5)
    peak_top5.to_csv(OUTPUT_DIR / "peak_stop_arrivals.csv", index=False)

    plot_arrival_histogram(st_sec, OUTPUT_DIR / "stop_arrival_histogram.png")

    # 4) Trip duration
    d = trip_durations_minutes(stop_times)
    avg_dur = avg_duration_per_route(trips, d)
    avg_dur.to_csv(OUTPUT_DIR / "avg_trip_duration_per_route.csv", index=False)

    outliers = duration_outliers(avg_dur)
    outliers["unusually_long"].to_csv(OUTPUT_DIR / "unusually_long_routes.csv", index=False)
    outliers["unusually_short"].to_csv(OUTPUT_DIR / "unusually_short_routes.csv", index=False)

    print("\nDONE. Outputs written to /outputs")

if __name__ == "__main__":
    main()