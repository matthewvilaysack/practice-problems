"""Create the practice tables and data. Safe to run again at any time."""
import time
from pathlib import Path
import psycopg2
from db import connect

for attempt in range(20):
    try:
        conn = connect()
        break
    except psycopg2.OperationalError as error:
        last_error = error
        time.sleep(1)
else:
    raise SystemExit(f"Could not reach Postgres.\n{last_error}")

with conn, conn.cursor() as cur:
    cur.execute(Path(__file__).with_name("seed.sql").read_text())
conn.close()
print("Database ready.")
