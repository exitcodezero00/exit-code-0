import duckdb

con = duckdb.connect("trips.duckdb")
con.sql("""
    CREATE OR REPLACE TABLE trips AS
    SELECT *, round(date_diff('second', started_at, ended_at) / 60, 1) AS minutes
    FROM 'trips.parquet'
""")

con.sql("SUMMARIZE trips").select("column_name, column_type, min, max").show()

con.sql("""
    SELECT monthname(started_at) AS month, count(*) AS trips,
           bar(count(*), 0, 130000, 30) AS chart
    FROM trips
    GROUP BY ALL
    ORDER BY min(started_at)
""").show()
con.close()
