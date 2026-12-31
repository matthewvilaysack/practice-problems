"""
PROBLEM 2: Refills due                    25 minutes, Postgres only

Tables (see seed.sql for the full definitions):
    inventory(sku, in_stock)
    patients(id, name, active)
    shipments(id, patient_id, sku, shipped_on, days_supply)

A) get_inventory(conn)
   Return a dict of {sku: in_stock}.

B) get_refills_due(conn, days)
   Return a list of (name, sku, runs_out_on) for supplies that run out
   within `days` days from today, or have already run out.
   - A shipment runs out on shipped_on + days_supply.
   - Only the latest shipment counts for each patient and product.
   - Active patients only.
   - Soonest first, then by name.

Do the work in SQL. Pass `days` as a query parameter.
"""
import datetime

from db import connect


def expect(label, got, expected):
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}  {label}")
    print(f"      expected {expected}")
    print(f"      got      {got}")
    assert got == expected, label


def db_today(conn):
    # The seed dates are relative to the database's CURRENT_DATE, which can
    # differ from this machine's date because the container runs in UTC.
    with conn.cursor() as cur:
        cur.execute("SELECT CURRENT_DATE")
        return cur.fetchone()[0]


def day(conn, n):
    return db_today(conn) + datetime.timedelta(days=n)


def refills(conn, days):
    return [tuple(row) for row in get_refills_due(conn, days)]


def get_inventory(conn):
    with conn.cursor() as cur:
        cur.execute("SELECT sku, in_stock FROM inventory")
        return dict(cur.fetchall())


def get_refills_due(conn, days):
#    Return a list of (name, sku, runs_out_on) for supplies that run out
#    within `days` days from today, or have already run out.
#    - A shipment runs out on shipped_on + days_supply.
#    - Only the latest shipment counts for each patient and product.
#    - Active patients only.
#    - Soonest first, then by name.
    with conn.cursor() as cur:
        query = """
        WITH latest AS (
            SELECT DISTINCT ON (patient_id, sku)
                   patient_id, sku, shipped_on + days_supply AS runs_out_on
            FROM shipments
            ORDER BY patient_id, sku, shipped_on DESC
        )
        SELECT p.name, latest.sku, latest.runs_out_on
        FROM latest
        JOIN patients p ON p.id = latest.patient_id
        WHERE p.active
          AND latest.runs_out_on <= CURRENT_DATE + %s
        ORDER BY latest.runs_out_on, p.name
        """
        #  shipment runs out on shipped_on + days_supply.
        cur.execute(query, (days,))
        return cur.fetchall()


def test_get_inventory(conn):
    expect(
        "loads inventory",
        get_inventory(conn),
        {"CATH-14": 100, "FOAM-4": 50, "GLUC-2": 1},
    )


def test_refills_due_in_7_days(conn):
    expect(
        "refills due in 7 days, latest shipment only, active patients only",
        refills(conn, 7),
        [
            ("Chloe", "GLUC-2", day(conn, -6)),
            ("Ana", "CATH-14", day(conn, 5)),
            ("Elena", "CATH-14", day(conn, 7)),
        ],
    )


def test_refills_due_today_only(conn):
    expect(
        "days=0 returns only supplies already run out or running out today",
        refills(conn, 0),
        [("Chloe", "GLUC-2", day(conn, -6))],
    )


if __name__ == "__main__":
    conn = connect()
    try:
        test_get_inventory(conn)
        test_refills_due_in_7_days(conn)
        test_refills_due_today_only(conn)
        print("\nAll tests passed.")
    finally:
        conn.close()
