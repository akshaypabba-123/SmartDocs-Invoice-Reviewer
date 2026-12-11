
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("invoices.db")


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS invoices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vendor TEXT NOT NULL,
                invoice_number TEXT NOT NULL,
                total TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(vendor, invoice_number)
            )
        """)


def check_duplicate(vendor, invoice_number, total):
    if not vendor or not invoice_number:
        return None

    vendor = " ".join(vendor.split()).lower()
    invoice_number = invoice_number.strip().upper()

    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("""
            INSERT OR IGNORE INTO invoices
            (vendor, invoice_number, total)
            VALUES (?, ?, ?)
        """, (vendor, invoice_number, total))

        return cursor.rowcount == 0
