
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "analytics.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id TEXT,
            customer_name TEXT,
            product_id TEXT,
            product_name TEXT,
            category TEXT,
            quantity INTEGER,
            price REAL,
            total_value REAL,
            order_date TEXT,
            shipment_id TEXT,
            delivery_days INTEGER,
            status TEXT,
            delivery_delay INTEGER
        )
    """)

    connection.commit()
    connection.close()


def save_analytics(df):

    connection = get_connection()

    try:
        df.to_sql(
            "order_items",
            connection,
            if_exists="replace",
            index=False
        )
    finally:
        connection.close()


def fetch_data():

    connection = get_connection()

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM order_items")

        rows = cursor.fetchall()

        return rows

    finally:
        connection.close()
