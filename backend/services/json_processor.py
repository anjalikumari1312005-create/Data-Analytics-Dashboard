
import json
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def flatten_orders():

    file_path = DATA_DIR / "Orders.json"

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    flattened_data = []

    for order in data.get("orders", []):

        customer = order.get("customer") or {}

        for item in order.get("items") or []:

            quantity = pd.to_numeric(
                item.get("qty"), errors="coerce"
            )

            price = pd.to_numeric(
                item.get("price"), errors="coerce"
            )

            flattened_data.append({
                "order_id": order.get("order_id"),
                "customer_id": customer.get("id"),
                "customer_name": customer.get("name"),
                "product_id": item.get("product_id"),
                "quantity": quantity,
                "price": price,
                "order_date": order.get("order_date")
            })

    df = pd.DataFrame(flattened_data)

    if df.empty:
        return df
    df = df.drop_duplicates()

    # Handle missing and invalid numeric values
    df["quantity"] = pd.to_numeric(
        df["quantity"], errors="coerce"
    ).fillna(0)

    df["price"] = pd.to_numeric(
        df["price"], errors="coerce"
    ).fillna(0)

    # Prevent negative quantities and prices
    df.loc[df["quantity"] < 0, "quantity"] = 0
    df.loc[df["price"] < 0, "price"] = 0

    # Convert dates and identify invalid date values
    df["order_date"] = pd.to_datetime(
        df["order_date"], errors="coerce"
    )

    # Remove records with invalid or missing order dates
    df = df.dropna(subset=["order_date"])

    df["total_value"] = df["quantity"] * df["price"]

    return df
