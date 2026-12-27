import duckdb

con = duckdb.connect("trips.duckdb", read_only=True)

con.sql("""
    WITH days AS (
        SELECT DISTINCT start_station AS station, started_at::DATE AS day FROM trips
    )
    SELECT station, day, day - lag(day) OVER (PARTITION BY station ORDER BY day) AS gap
    FROM days
    QUALIFY gap > 1
""").show()

con.sql("""
    SELECT trip_id, started_at, ended_at, minutes
    FROM trips
    WHERE ended_at < started_at
    ORDER BY started_at
""").show()
