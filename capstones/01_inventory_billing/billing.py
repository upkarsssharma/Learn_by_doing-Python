"""Billing engine, logging & CSV/JSON export for Capstone 1."""

import csv
import json
import logging
from pathlib import Path
import sqlite3
from db import (
    connect_sqlite,
    get_product,
    list_products,
    upsert_product,
)
from models import InvoiceItem, Product

logger = logging.getLogger("inventory_billing")


def create_invoice(
    conn: sqlite3.Connection,
    inv_id: str,
    customer: str,
    cart: list[tuple[str, int]],
    gst_rate: float = 5.0,
) -> dict:
    items: list[InvoiceItem] = []
    for sku, qty in cart:
        prod = get_product(conn, sku)
        if prod is None:
            raise KeyError(f"Unknown SKU: {sku}")
        if prod.stock < qty:
            raise ValueError(f"Low stock for {sku}: {prod.stock}")
        items.append(InvoiceItem(prod, qty))

    subtotal = round(sum(i.line_total() for i in items), 2)
    gst = round(subtotal * gst_rate / 100, 2)
    total = round(subtotal + gst, 2)

    for it in items:
        it.product.stock -= it.qty
        upsert_product(conn, it.product)

    sql = (
        "INSERT INTO invoices (inv_id, customer, subtotal, "
        "gst, total) VALUES (?, ?, ?, ?, ?)"
    )
    vals = (inv_id, customer.strip(), subtotal, gst, total)
    conn.execute(sql, vals)
    conn.commit()
    logger.info("Created %s for %s: %.2f", inv_id, customer, total)
    return {
        "inv_id": inv_id,
        "customer": customer.strip(),
        "subtotal": subtotal,
        "gst": gst,
        "total": total,
        "items": [
            {
                "sku": i.product.sku,
                "qty": i.qty,
                "amt": i.line_total(),
            }
            for i in items
        ],
    }


def export_inventory_csv(
    conn: sqlite3.Connection, dest: Path
) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["sku", "name", "price", "stock"])
        for p in list_products(conn):
            w.writerow([p.sku, p.name, p.price, p.stock])
    return dest


def export_invoice_json(invoice: dict, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(invoice, indent=2), encoding="utf-8")
    return dest


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    conn = connect_sqlite(":memory:")
    upsert_product(conn, Product("RICE5", "Basmati Rice", 420, 10))
    upsert_product(conn, Product("CHAI1", "Assam Chai", 180, 15))
    cart = [("RICE5", 2), ("CHAI1", 1)]
    inv = create_invoice(conn, "INV-101", "Asha", cart)
    print(json.dumps(inv, indent=2))
    conn.close()
