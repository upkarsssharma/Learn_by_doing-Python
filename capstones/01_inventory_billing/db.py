"""SQLite storage layer (with optional MySQL extension notes)."""

from pathlib import Path
import sqlite3
from models import Product


def connect_sqlite(
    db_path: Path | str = ":memory:",
) -> sqlite3.Connection:
    conn = sqlite3.connect(str(db_path))
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS products (
            sku TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            stock INTEGER NOT NULL
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS invoices (
            inv_id TEXT PRIMARY KEY,
            customer TEXT NOT NULL,
            subtotal REAL NOT NULL,
            gst REAL NOT NULL,
            total REAL NOT NULL
        )
        """
    )
    conn.commit()
    return conn


def upsert_product(conn: sqlite3.Connection, prod: Product) -> None:
    sql = (
        "INSERT INTO products (sku, name, price, stock) "
        "VALUES (?, ?, ?, ?) "
        "ON CONFLICT(sku) DO UPDATE SET "
        "name=excluded.name, price=excluded.price, "
        "stock=excluded.stock"
    )
    conn.execute(sql, (prod.sku, prod.name, prod.price, prod.stock))
    conn.commit()


def get_product(
    conn: sqlite3.Connection, sku: str
) -> Product | None:
    sql = "SELECT sku, name, price, stock FROM products WHERE sku=?"
    row = conn.execute(sql, (sku.strip().upper(),)).fetchone()
    return Product(*row) if row else None


def list_products(conn: sqlite3.Connection) -> list[Product]:
    sql = (
        "SELECT sku, name, price, stock "
        "FROM products ORDER BY sku"
    )
    return [Product(*r) for r in conn.execute(sql).fetchall()]
