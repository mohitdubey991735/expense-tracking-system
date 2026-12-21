import sqlite3
from pathlib import Path


DATABASE_PATH = Path(__file__).resolve().parent.parent / "expenses.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                expense_date TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                notes TEXT NOT NULL
            )
            """
        )


def fetch_expenses_for_date(expense_date):
    initialize_database()
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT amount, category, notes FROM expenses WHERE expense_date = ?",
            (expense_date,),
        ).fetchall()
    return [dict(row) for row in rows]


def replace_expenses_for_date(expense_date, expenses):
    initialize_database()
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM expenses WHERE expense_date = ?",
            (expense_date,),
        )
        connection.executemany(
            """
            INSERT INTO expenses (expense_date, amount, category, notes)
            VALUES (?, ?, ?, ?)
            """,
            [
                (
                    expense_date,
                    expense["amount"],
                    expense["category"],
                    expense["notes"],
                )
                for expense in expenses
            ],
        )


def fetch_expense_summary(start_date, end_date):
    initialize_database()
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT category, SUM(amount) AS total
            FROM expenses
            WHERE expense_date BETWEEN ? AND ?
            GROUP BY category
            """,
            (start_date, end_date),
        ).fetchall()
    return [dict(row) for row in rows]
