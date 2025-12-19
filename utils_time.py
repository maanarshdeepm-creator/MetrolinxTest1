def gtfs_time_to_seconds(t: str) -> int:
    """
    GTFS time can exceed 24:00:00. This function supports that.
    """
    h, m, s = map(int, t.split(":"))
    return h * 3600 + m * 60 + s