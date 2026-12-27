import duckdb
import pandas as pd

stations = pd.DataFrame({
    "station": ["Central Station", "City Hall", "Market Square", "Harbor Gate",
                "Riverside", "University", "Tech Park", "Old Town", "Museum", "Stadium"],
    "district": ["Downtown"] * 3 + ["Waterfront"] * 2 + ["Campus"] * 2
                + ["Historic"] * 2 + ["East Side"],
})

by_district = duckdb.sql("""
    SELECT district, count(*) AS trips
    FROM 'trips.parquet' JOIN stations ON start_station = station
    GROUP BY district ORDER BY trips DESC
""").df()

print(type(by_district))
print(by_district)
