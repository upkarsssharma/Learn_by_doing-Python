def safe_split(bill_str: str, people_str: str):
    try:
        bill = float(bill_str)
        people = int(people_str)
        share = bill / people
    except ValueError:
        print("Error: Sirf valid numbers daliye.")
    except ZeroDivisionError:
        print("Error: People 0 nahi ho sakte.")
    else:
        print(f"Per person: Rs {share:,.2f}")
    finally:
        print("Check complete.")

safe_split("1200", "4")
safe_split("1200", "0")
safe_split("abc", "4")
