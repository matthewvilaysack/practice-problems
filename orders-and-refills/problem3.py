"""
PROBLEM 3: Backorder report               40 minutes, API + Postgres

Combine both skills. Write run(conn), which:
  1. Fetches every order from http://127.0.0.1:8010/clinic-orders
     (same format and paging as problem 1).
  2. Loads stock from the inventory table.
  3. Finds orders we can't fill, using the same rules as problem 1.
  4. Saves each one to backorders(order_id, sku, short_by).
     short_by = quantity ordered minus the stock left at that moment.
  5. Returns {"saved": <count>, "invalid": [<order ids>]}.

Also:
  - Some orders arrive with qty missing (null). Don't crash. Report their
    ids as invalid and don't save them.
  - Running it twice must not fail or create duplicate rows.
  - Don't change the inventory table.

Split it into small functions. run(conn) should read like a summary.
"""
import requests

from db import connect

ORDERS_URL = "http://127.0.0.1:8010/clinic-orders"


def run(conn):
    orders = get_all_orders()
    valid, invalid = sanitize(orders)
    inventory = get_inventory(conn)
    backorders = find_backorders(valid, inventory)
    save_backorders(conn, backorders)
    return {"saved": len(backorders), "invalid": invalid}


def get_all_orders():
    page = 1
    orders = []
    while page is not None:
        resp = requests.get(ORDERS_URL, params={"page": page}, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        # Get all orders for this page
        orders.extend(data["orders"])
        page = data["next_page"]
    return orders


def get_inventory(conn):
    with conn.cursor() as cur:
        cur.execute("SELECT sku, in_stock FROM inventory")
        return dict(cur.fetchall())


def sanitize(orders):
    """Return (orders with a quantity, ids of orders without one)."""
    valid = []
    invalid = []
    for order in orders:
        if order["qty"] is None:
            invalid.append(order["id"])
        else:
            valid.append(order)
    return valid, invalid


def save_backorders(conn, backorders):
    """Save each (order_id, sku, short_by). Safe to run twice."""
    with conn:                          # commits at the end
        with conn.cursor() as cur:
            for backorder in backorders:
                cur.execute(
                    """
                    INSERT INTO backorders (order_id, sku, short_by)
                    VALUES (%s, %s, %s)
                    ON CONFLICT (order_id) DO UPDATE
                    SET sku = EXCLUDED.sku, short_by = EXCLUDED.short_by
                    """,
                    backorder,
                )


def find_backorders(orders, inventory):
    """Return (order_id, sku, short_by) for each order we can't fill."""
    remaining = dict(inventory)
    backorders = []
    for order in orders:
        sku = order["sku"]
        qty = order["qty"]
        in_stock = remaining.get(sku, 0)
        if qty > in_stock:
            backorders.append((order["id"], sku, qty - in_stock))
        else:
            remaining[sku] = in_stock - qty
    return backorders


if __name__ == "__main__":
    conn = connect()
    try:
        print(run(conn))
    finally:
        conn.close()
