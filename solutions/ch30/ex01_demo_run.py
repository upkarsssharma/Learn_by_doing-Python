from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "mini_projects/01_expense_tracker"))
import expense_tracker as et

conn = et.init_db(":memory:")
et.add_expense(conn, "food", "Chai samosa", 60)
et.add_expense(conn, "travel", "Auto", 120)
et.add_expense(conn, "food", "Lunch", 180)
print("Summary:", et.total_by_category(conn))
conn.close()
