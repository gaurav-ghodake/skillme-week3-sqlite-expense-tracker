import csv
from pathlib import Path
from db import add_expense, get_all, totals_by_category


class ExpenseTracker:

    def add(self, date, category, description, amount):
        return add_expense(date, category, description, amount)

    def get_expenses(self, month=None):
        return get_all(month)

    def get_summary(self, month=None):
        return totals_by_category(month)

    def import_csv(self, path):
        file_path = Path(path)

        if not file_path.is_file():
            raise FileNotFoundError(f"File not found: {path}")

        required_columns = {"date", "category", "description", "amount"}
        imported = 0
        skipped = 0

        with file_path.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
                raise ValueError(
                    "CSV must contain date, category, description and amount columns."
                )

            for row_number, row in enumerate(reader, start=2):
                try:
                    date = row["date"].strip()
                    category = row["category"].strip()
                    description = row["description"].strip()
                    amount = float(row["amount"])

                    if not date or not category or amount <= 0:
                        raise ValueError("Invalid expense details")

                    if self.add(date, category, description, amount):
                        imported += 1
                    else:
                        skipped += 1

                except (ValueError, TypeError) as error:
                    raise ValueError(
                        f"Invalid data on CSV row {row_number}: {error}"
                    ) from error

        return imported, skipped

