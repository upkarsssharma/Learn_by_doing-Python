import argparse


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="tracker", description="Personal Expense Tracker"
    )
    sub = p.add_subparsers(dest="cmd", required=True)

    add = sub.add_parser("add", help="naya kharcha jodiye")
    add.add_argument("category", choices=["food", "travel", "bills"])
    add.add_argument("note")
    add.add_argument("amount", type=float)

    ls = sub.add_parser("list", help="kharche dekhiye")
    ls.add_argument("--category", "-c")
    ls.add_argument("--limit", type=int, default=5)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.cmd == "add":
        print(f"Added {args.category}: {args.note} Rs {args.amount:.2f}")
    elif args.cmd == "list":
        print(f"Listing {args.limit} rows, category={args.category or 'all'}")


if __name__ == "__main__":
    main(["add", "food", "Lunch", "180"])
    main(["list", "-c", "travel", "--limit", "3"])
