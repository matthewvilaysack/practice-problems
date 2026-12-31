"""Check your work:  python check.py unfillable_orders
(or refills_due, or backorder_report)"""

import datetime
import importlib.util
import sys
import traceback
from pathlib import Path

HERE = Path(__file__).parent
failures = 0


def check(label, got, expected):
    global failures
    if got == expected:
        print(f"PASS  {label}")
    else:
        failures += 1
        print(f"FAIL  {label}\n      expected {expected}\n      got      {got}")


def check_unfillable_orders(mod):
    orders = mod.get_all_orders()
    check(
        "fetches all pages",
        [o["id"] for o in orders],
        ["A17", "A18", "A19", "A20", "A21"],
    )
    stock = {"CATH-14": 100, "FOAM-4": 50, "GLUC-2": 1}
    result = mod.find_unfillable(orders, stock)
    check("finds unfillable orders", [o["id"] for o in result], ["A19", "A20", "A21"])
    check(
        "leaves the inventory you passed in unchanged",
        stock,
        {"CATH-14": 100, "FOAM-4": 50, "GLUC-2": 1},
    )
    check("handles no orders", mod.find_unfillable([], stock), [])


def check_refills_due(mod):
    from db import connect

    conn = connect()
    try:
        check(
            "loads inventory",
            mod.get_inventory(conn),
            {"CATH-14": 100, "FOAM-4": 50, "GLUC-2": 1},
        )
        with conn.cursor() as cur:
            cur.execute("SELECT CURRENT_DATE")
            today = cur.fetchone()[0]

        def day(n):
            return today + datetime.timedelta(days=n)

        def refills(days):
            return [tuple(row) for row in mod.get_refills_due(conn, days)]

        check(
            "refills due in 7 days",
            refills(7),
            [
                ("Chloe", "GLUC-2", day(-6)),
                ("Ana", "CATH-14", day(5)),
                ("Elena", "CATH-14", day(7)),
            ],
        )
        check("uses the days parameter", refills(0), [("Chloe", "GLUC-2", day(-6))])
    finally:
        conn.close()


def check_backorder_report(mod):
    from db import connect

    conn = connect()

    def rows(query):
        other = connect()
        try:
            with other.cursor() as cur:
                cur.execute(query)
                return cur.fetchall()
        finally:
            other.close()

    try:
        with conn, conn.cursor() as cur:
            cur.execute("DELETE FROM backorders")
        expected = {"saved": 2, "invalid": ["C05"]}
        saved = [("C03", "CATH-14", 50), ("C04", "WALK-1", 1)]
        query = "SELECT order_id, sku, short_by FROM backorders ORDER BY order_id"
        check("returns the summary", mod.run(conn), expected)
        check("saves and commits backorders", rows(query), saved)
        check("second run gives the same summary", mod.run(conn), expected)
        check("second run adds no duplicates", rows(query), saved)
        check(
            "inventory table unchanged",
            rows("SELECT sku, in_stock FROM inventory ORDER BY sku"),
            [("CATH-14", 100), ("FOAM-4", 50), ("GLUC-2", 1)],
        )
    finally:
        conn.close()


CHECKS = {
    "unfillable_orders": check_unfillable_orders,
    "refills_due": check_refills_due,
    "backorder_report": check_backorder_report,
}


def main():
    args = sys.argv[1:]
    if len(args) != 1 or args[0] not in CHECKS:
        raise SystemExit(__doc__)
    problem = args[0]
    path = HERE / f"{problem}.py"
    sys.path.insert(0, str(HERE))
    try:
        spec = importlib.util.spec_from_file_location(f"p_{problem}", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        CHECKS[problem](mod)
    except AttributeError as error:
        if "module 'p_" not in str(error):
            raise
        name = str(error).split("'")[-2]
        raise SystemExit(f"\n{name}() isn't in {path.name} yet.") from error
    except Exception as error:
        traceback.print_exc()
        text = str(error)
        if "8010" in text and "refused" in text:
            print("\nIs the fake API running? Start it with: python fake_api.py")
        elif "5433" in text:
            print("\nIs Postgres running? Try: docker compose up -d")
        raise SystemExit("\nStopped by the error above.") from error
    if failures:
        raise SystemExit(f"\n{failures} check(s) failed.")
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
