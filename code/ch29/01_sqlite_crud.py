import sqlite3

# ":memory:" runs cleanly with zero leftover file
conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute(
    "CREATE TABLE txns (id INTEGER PRIMARY KEY, item TEXT, amt INT)"
)
cur.execute(
    "INSERT INTO txns (item, amt) VALUES (?, ?)", ("Chai", 30)
)
cur.execute(
    "INSERT INTO txns (item, amt) VALUES (?, ?)", ("Samosa", 40)
)
conn.commit()

print("Read :", cur.execute("SELECT * FROM txns").fetchall())
cur.execute("UPDATE txns SET amt = ? WHERE item = ?", (35, "Chai"))
conn.commit()
print("After:", cur.execute("SELECT * FROM txns").fetchall())

cur.execute("DROP TABLE txns")
conn.close()
print("Table deleted & connection closed cleanly.")
