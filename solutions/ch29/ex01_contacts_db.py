import sqlite3

with sqlite3.connect(":memory:") as conn:
    conn.execute("CREATE TABLE contacts (name TEXT, phone TEXT)")
    conn.execute(
        "INSERT INTO contacts VALUES (?, ?)", ("Asha", "98111")
    )
    rows = conn.execute("SELECT * FROM contacts").fetchall()
    print("Contacts:", rows)
