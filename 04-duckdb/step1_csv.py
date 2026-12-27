import duckdb

duckdb.sql("SELECT * FROM 'trips.csv' LIMIT 5").show()
duckdb.sql("DESCRIBE SELECT * FROM 'trips.csv'").show()
duckdb.sql("SELECT count(*) AS trips FROM 'trips.csv'").show()
