# Orders and refills

Three timed practice problems for interviews that ask you to call an API and query Postgres.

| Problem | Skill | Time |
| --- | --- | --- |
| `problem1.py` | API and paging | 15 min |
| `problem2.py` | Postgres | 25 min |
| `problem3.py` | Both together | 40 min |

The prompt is at the top of each file, with my solution below it.

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
docker compose up -d
python reset_db.py
python fake_api.py    # leave this running in a second terminal
python check.py 1     # or 2, or 3
```

`docker compose down` stops and removes the database.
