"""Fake orders API. Leave this running in its own terminal pane."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse


def order(order_id, patient_id, sku, qty):
    return {"id": order_id, "patient_id": patient_id, "sku": sku, "qty": qty}


ROUTES = {
    "/orders": [
        [order("A17", 4, "CATH-14", 90), order("A18", 2, "FOAM-4", 20)],
        [order("A19", 5, "CATH-14", 60), order("A20", 1, "WALK-1", 1)],
        [order("A21", 3, "GLUC-2", 2)],
    ],
    "/clinic-orders": [
        [
            order("C01", 1, "CATH-14", 90),
            order("C02", 2, "FOAM-4", 20),
            order("C03", 5, "CATH-14", 60),
        ],
        [order("C04", 3, "WALK-1", 1), order("C05", 3, "GLUC-2", None)],
        [order("C06", 3, "GLUC-2", 1), order("C07", 4, "CATH-14", 10)],
    ],
}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        pages = ROUTES.get(url.path)
        page = int(parse_qs(url.query).get("page", ["1"])[0])
        if pages is None or not 1 <= page <= len(pages):
            return self.reply(404, {"error": "not found"})
        next_page = page + 1 if page < len(pages) else None
        self.reply(200, {"orders": pages[page - 1], "next_page": next_page})

    def reply(self, status, body):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())


if __name__ == "__main__":
    print("Fake API running at http://127.0.0.1:8010/orders?page=1")
    HTTPServer(("127.0.0.1", 8010), Handler).serve_forever()
