"""
PROBLEM 1: Orders we can't fill           15 minutes, API only

GET http://127.0.0.1:8010/orders?page=1 returns
    {"orders": [{"id", "patient_id", "sku", "qty"}, ...], "next_page": 2}
next_page is null on the last page.

Return the orders we can't fill from INVENTORY.
  - Fill orders in arrival order. Filled orders use up stock.
  - Skip an order we can't fill, and leave the stock for later orders.
  - A product that isn't listed has zero stock.

Write get_all_orders() and find_unfillable(orders, inventory).
"""

import requests

ORDERS_URL = "http://127.0.0.1:8010/orders"
INVENTORY = {"CATH-14": 100, "FOAM-4": 50, "GLUC-2": 1}


# Create an order fill function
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


def find_unfillable(orders, inventory):
    r = dict(inventory)
    unfillable = []
    for o in orders:
        sku = o["sku"]
        in_stock = r.get(sku, 0)
        if o["qty"] > in_stock:
            unfillable.append(o)
        else:
            r[sku] = in_stock - o["qty"]
    return unfillable


def expect(label, got, expected):
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}  {label}")
    print(f"      expected {expected}")
    print(f"      got      {got}")
    assert got == expected, label


def ids(orders):
    return [o["id"] for o in orders]


def test_order_larger_than_stock_is_unfillable_and_keeps_the_stock():
    orders = [
        {"id": "S1", "patient_id": "P1", "sku": "CATH-14", "qty": 50},
        {"id": "S2", "patient_id": "P2", "sku": "CATH-14", "qty": 30},
    ]
    result = find_unfillable(orders, {"CATH-14": 30})
    expect("order for 50 with 30 in stock is unfillable", ids(result), ["S1"])


def test_order_within_stock_is_filled():
    orders = [{"id": "E1", "patient_id": "P1", "sku": "CATH-14", "qty": 50}]
    result = find_unfillable(orders, {"CATH-14": 60})
    expect("order for 50 with 60 in stock is filled", ids(result), [])


def test_live_orders_against_inventory():
    orders = get_all_orders()
    expect("fetches every page", ids(orders), ["A17", "A18", "A19", "A20", "A21"])
    result = find_unfillable(orders, INVENTORY)
    expect("unfillable live orders", ids(result), ["A19", "A20", "A21"])


if __name__ == "__main__":
    test_order_larger_than_stock_is_unfillable_and_keeps_the_stock()
    test_order_within_stock_is_filled()
    test_live_orders_against_inventory()
    print("\nAll tests passed.")
