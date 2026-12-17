"""Convert the raw IBM AML CSV into a typed Parquet file"""

# Import 
import sys
import duckdb

# Set source and destination location to Parquet path
src, dst = sys.argv[1], sys.argv[2]

# Rename columns: the raw file has two columns both called "Account".
# Bank codes stay as text so leading zeros are kept.
cols = {
    "ts_raw": "VARCHAR", "from_bank": "VARCHAR", "from_account": "VARCHAR",
    "to_bank": "VARCHAR", "to_account": "VARCHAR",
    "amount_received": "DOUBLE", "receiving_currency": "VARCHAR",
    "amount_paid": "DOUBLE", "payment_currency": "VARCHAR",
    "payment_format": "VARCHAR", "is_laundering": "TINYINT",
}

duckdb.sql(f"""
COPY (
    SELECT
        row_number() OVER () AS txn_id,
        strptime(ts_raw, '%Y/%m/%d %H:%M') AS ts,
        * EXCLUDE (ts_raw)
    FROM read_csv('{src}', header = true, columns = {cols})
) TO '{dst}' (FORMAT parquet)
""")

print(duckdb.sql(f"SELECT count(*) AS n_rows, sum(is_laundering) AS n_laundering FROM '{dst}'"))

