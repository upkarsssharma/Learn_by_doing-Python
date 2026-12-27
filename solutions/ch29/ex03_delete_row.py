import sqlite3

with sqlite3.connect(":memory:") as conn:
    conn.execute("CREATE TABLE logs (id INT, msg TEXT)")
    rows = [(1, "ok"), (2, "old")]
    conn.executemany("INSERT INTO logs VALUES (?, ?)", rows)
    conn.execute("DELETE FROM logs WHERE id = ?", (2,))
    print(conn.execute("SELECT * FROM logs").fetchall())
