import sqlite3
DB_NAME = "expenses.db"
def connect_db():
    return sqlite3.connect(DB_NAME)
def initialize_db():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            transaction_type TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()
def add_transaction(title, category, amount, transaction_type, transaction_date):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO transactions
        (title, category, amount, transaction_type, date)
        VALUES (?, ?, ?, ?, ?)
    """, (title, category, amount, transaction_type, transaction_date))
    conn.commit()
    conn.close()
def get_transactions():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM transactions ORDER BY date DESC, id DESC")
    data = cursor.fetchall()
    conn.close()
    return data
def delete_transaction(transaction_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM transactions WHERE id = ?",
        (transaction_id,)
    )
    conn.commit()
    conn.close()
def update_transaction(transaction_id, title, category, amount, transaction_type, transaction_date):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE transactions
        SET title = ?, category = ?, amount = ?,
            transaction_type = ?, date = ?
        WHERE id = ?
    """, (title, category, amount, transaction_type, transaction_date, transaction_id))
    conn.commit()
    conn.close()