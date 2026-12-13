import argparse
import sys

from tracker import ExpenseTracker


def main():
    parser = argparse.ArgumentParser(
        description="PyAnalytics - SQLite Expense Tracker"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Import command
    import_parser = subparsers.add_parser(
        "import", help="Import expenses from a CSV file"
    )
    import_parser.add_argument("path", help="Path to CSV file")

    # Summary command
    summary_parser = subparsers.add_parser(
        "summary", help="Show expense totals by category"
    )
    summary_parser.add_argument(
        "--month",
        help="Filter expenses by month (YYYY-MM)"
    )

    # Add command
    add_parser = subparsers.add_parser(
        "add", help="Add a new expense"
    )
    add_parser.add_argument("--date", required=True, help="Expense date (YYYY-MM-DD)")
    add_parser.add_argument("--category", required=True, help="Expense category")
    add_parser.add_argument("--description", required=True, help="Expense description")
    add_parser.add_argument("--amount", required=True, type=float, help="Expense amount")

    args = parser.parse_args()
    tracker = ExpenseTracker()

    try:
        if args.command == "import":
            imported, skipped = tracker.import_csv(args.path)
            print(f"Import completed: {imported} added, {skipped} duplicates skipped.")

        elif args.command == "summary":
            if args.month and (
                len(args.month) != 7
                or args.month[4] != "-"
                or not args.month[:4].isdigit()
                or not args.month[5:].isdigit()
                or not 1 <= int(args.month[5:]) <= 12
            ):
                raise ValueError("Month must be in YYYY-MM format.")

            totals = tracker.get_summary(args.month)

            if not totals:
                print("No expenses found.")
            else:
                print("\nExpense Summary")
                print("-------------------------")
                grand_total = 0

                for category, amount in totals:
                    print(f"{category}: Rs. {amount:.2f}")
                    grand_total += amount

                print("-------------------------")
                print(f"Total: Rs. {grand_total:.2f}")

        elif args.command == "add":
            if args.amount <= 0:
                raise ValueError("Amount must be greater than zero.")

            added = tracker.add(
                args.date,
                args.category,
                args.description,
                args.amount
            )

            if added:
                print("Expense added successfully.")
            else:
                print("This expense already exists.")

    except (FileNotFoundError, ValueError, RuntimeError) as error:
        print(f"Error: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()

