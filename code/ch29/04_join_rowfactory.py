import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row  # read rows like dicts
conn.executescript("""
CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT
);
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(id),
    amount REAL CHECK (amount > 0)
);
CREATE INDEX idx_orders_customer ON orders(customer_id);
""")
conn.executemany(
    "INSERT INTO customers (name, city) VALUES (?, ?)",
    [("Asha", "Gwalior"), ("Ravi", "Delhi"), ("Neha", "Mumbai")],
)
conn.executemany(
    "INSERT INTO orders (customer_id, amount) VALUES (?, ?)",
    [(1, 250), (1, 120), (2, 560)],
)
conn.commit()

sql = """
SELECT c.name, c.city,
       COUNT(o.id) AS n,
       COALESCE(SUM(o.amount), 0) AS total
FROM customers c LEFT JOIN orders o ON o.customer_id = c.id
GROUP BY c.id ORDER BY total DESC
"""
for row in conn.execute(sql):
    print(
        f"{row['name']:<5} {row['city']:<8} "
        f"orders={row['n']} total={row['total']}"
    )

cur = conn.execute(
    "UPDATE orders SET amount = amount * 1.05 "
    "WHERE customer_id = ?",
    (1,),
)
print("Rows updated:", cur.rowcount)
conn.commit()
conn.close()
