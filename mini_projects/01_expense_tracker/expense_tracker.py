"""Mini-Project 1: CLI Expense Tracker (Python + SQLite)."""

from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).parent / "expenses.db"


def init_db(db_path: Path | str = DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(str(db_path))
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            note TEXT,
            amount REAL NOT NULL
        )
        """
    )
    conn.commit()
    return conn


def add_expense(
    conn: sqlite3.Connection,
    category: str,
    note: str,
    amount: float,
) -> None:
    if amount <= 0:
        raise ValueError("Amount positive hona chahiye")
    sql = (
        "INSERT INTO expenses (category, note, amount) "
        "VALUES (?, ?, ?)"
    )
    conn.execute(
        sql, (category.strip().title(), note.strip(), amount)
    )
    conn.commit()


def list_expenses(conn: sqlite3.Connection) -> list[tuple]:
    sql = (
        "SELECT id, category, note, amount "
        "FROM expenses ORDER BY id"
    )
    return conn.execute(sql).fetchall()


def total_by_category(conn: sqlite3.Connection) -> list[tuple]:
    sql = (
        "SELECT category, ROUND(SUM(amount), 2) "
        "FROM expenses GROUP BY category ORDER BY SUM(amount) DESC"
    )
    return conn.execute(sql).fetchall()


def main() -> None:
    conn = init_db()
    print("=== CLI Expense Tracker (SQLite) ===")
    while True:
        print("\n1. Add  2. View  3. Summary  4. Exit")
        choice = input("Option (1-4): ").strip()
        if choice == "1":
            cat = input("Category (Food/Travel/Bills): ")
            note = input("Note: ")
            try:
                amt = float(input("Amount (Rs): "))
                add_expense(conn, cat, note, amt)
                print("Saved!")
            except ValueError as err:
                print("Invalid input:", err)
        elif choice == "2":
            for eid, cat, note, amt in list_expenses(conn):
                line = f"#{eid} | {cat:<8} | Rs {amt:>8,.2f}"
                print(f"{line} | {note}")
        elif choice == "3":
            for cat, tot in total_by_category(conn):
                print(f"  {cat:<10}: Rs {tot:,.2f}")
        elif choice == "4":
            conn.close()
            print("Bye! Data saved in expenses.db")
            break
        else:
            print("1 se 4 ke beech chuniye.")


if __name__ == "__main__":
    main()
