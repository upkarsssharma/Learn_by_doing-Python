import sqlite3

with sqlite3.connect(":memory:") as conn:
    conn.execute("CREATE TABLE items (name TEXT, price INT)")
    conn.execute("INSERT INTO items VALUES (?, ?)", ("Oil", 140))
    conn.execute(
        "UPDATE items SET price=? WHERE name=?", (155, "Oil")
    )
    print(conn.execute("SELECT * FROM items").fetchall())
