import sqlite3

DB_NAME = "expenses.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            amount REAL NOT NULL,
            UNIQUE(date, category, description, amount)
        )
    """)
    conn.commit()
    return conn


def add_expense(date, category, description, amount):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT OR IGNORE INTO expenses
            (date, category, description, amount)
            VALUES (?, ?, ?, ?)
        """, (date, category, description, amount))

        conn.commit()
        added = cursor.rowcount == 1
        conn.close()
        return added

    except sqlite3.Error as error:
        raise RuntimeError(f"Database error: {error}")


def get_all(month=None):
    conn = get_connection()
    cursor = conn.cursor()

    if month:
        cursor.execute(
            "SELECT * FROM expenses WHERE date LIKE ? ORDER BY date",
            (month + "%",)
        )
    else:
        cursor.execute("SELECT * FROM expenses ORDER BY date")

    rows = cursor.fetchall()
    conn.close()
    return rows


def totals_by_category(month=None):
    conn = get_connection()
    cursor = conn.cursor()

    if month:
        cursor.execute("""
            SELECT category, SUM(amount)
            FROM expenses
            WHERE date LIKE ?
            GROUP BY category
        """, (month + "%",))
    else:
        cursor.execute("""
            SELECT category, SUM(amount)
            FROM expenses
            GROUP BY category
        """)

    totals = cursor.fetchall()
    conn.close()
    return totals

