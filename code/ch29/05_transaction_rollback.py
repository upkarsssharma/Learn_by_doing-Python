import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute(
    "CREATE TABLE stock (sku TEXT PRIMARY KEY, qty INT CHECK (qty >= 0))"
)
conn.execute("INSERT INTO stock VALUES ('RICE5', 3)")
conn.commit()

try:
    with conn:  # transaction: all or nothing
        conn.execute("UPDATE stock SET qty = qty - 2 WHERE sku = 'RICE5'")
        conn.execute("UPDATE stock SET qty = qty - 2 WHERE sku = 'RICE5'")
except sqlite3.IntegrityError as e:
    print("Rolled back:", e)

print("Stock now:", conn.execute("SELECT qty FROM stock").fetchone()[0])
conn.close()
