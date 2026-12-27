"""Connect to MySQL if installed, else SQLite fallback demo."""

import sqlite3
import sys

print("Python executable:", sys.executable)

try:
    import mysql.connector  # pip install mysql-connector-python
    HAS_MYSQL = True
except ImportError:
    HAS_MYSQL = False

print("mysql-connector installed?:", HAS_MYSQL)

# Fallback demo using exact same CRUD workflow
with sqlite3.connect(":memory:") as conn:
    conn.execute(
        "CREATE TABLE products (id INT, name TEXT, price INT)"
    )
    conn.execute(
        "INSERT INTO products VALUES (?, ?, ?)", (1, "Rice", 420)
    )
    conn.execute(
        "UPDATE products SET price=? WHERE id=?", (450, 1)
    )
    rows = conn.execute("SELECT * FROM products").fetchall()
    print("Catalog rows:", rows)
    conn.execute("DELETE FROM products WHERE id=?", (1,))
    rows = conn.execute("SELECT * FROM products").fetchall()
    print("After delete:", rows)
