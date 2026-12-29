import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute(
    "CREATE TABLE stock ("
    "sku TEXT PRIMARY KEY, qty INT CHECK (qty >= 0))"
)
conn.execute("INSERT INTO stock VALUES ('RICE5', 3)")
conn.commit()

try:
    with conn:  # transaction: all or nothing
        sql = "UPDATE stock SET qty = qty - 2 WHERE sku = 'RICE5'"
        conn.execute(sql)
        conn.execute(sql)
except sqlite3.IntegrityError as e:
    print("Rolled back:", e)

left = conn.execute("SELECT qty FROM stock").fetchone()[0]
print("Stock now:", left)
conn.close()
