# Orders and refills

Three timed practice problems for interviews that ask you to call an API and query Postgres.

| Problem | Skill | Time |
| --- | --- | --- |
| `unfillable_orders.py` | API and paging | 15 min |
| `refills_due.py` | Postgres | 25 min |
| `backorder_report.py` | Both together | 40 min |

The prompt is at the top of each file, with my solution below it.

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
docker compose up -d
python reset_db.py
python fake_api.py    # leave this running in a second terminal
python check.py unfillable_orders    # or refills_due, or backorder_report
```

`docker compose down` stops and removes the database.
