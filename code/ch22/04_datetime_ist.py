from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

IST = ZoneInfo("Asia/Kolkata")
bill_time = datetime(2026, 12, 29, 21, 15, tzinfo=IST)
print("Bill time :", bill_time.strftime("%d-%m-%Y %I:%M %p"))
print("ISO       :", bill_time.isoformat())
utc_hhmm = bill_time.astimezone(ZoneInfo("UTC")).strftime("%H:%M")
print("UTC       :", utc_hhmm)

due = date(2026, 12, 29) + timedelta(days=15)
print("Due date :", due, due.strftime("%A"))

parsed = datetime.strptime("05/01/2027", "%d/%m/%Y")
print("Parsed    :", parsed.date())
print("Days left :", (parsed.date() - date(2026, 12, 29)).days)
