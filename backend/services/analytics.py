
import pandas as pd

from services.json_processor import flatten_orders
from services.csv_processor import load_products
from services.xml_processor import load_shipments


def generate_analytics():

    # Load datasets
    orders = flatten_orders()
    products = load_products()
    shipments = load_shipments()

    if orders.empty:
        return orders

    # Standardize IDs
    orders["order_id"] = orders["order_id"].astype("string").str.strip()
    orders["product_id"] = orders["product_id"].astype("string").str.strip()

    products["product_id"] = products["product_id"].astype("string").str.strip()
    shipments["order_id"] = shipments["order_id"].astype("string").str.strip()

    # Join orders and products
    result = pd.merge(
        orders,
        products,
        on="product_id",
        how="left",
        validate="many_to_one"
    )

    result["product_name"] = result["product_name"].fillna("Unknown")
    result["category"] = result["category"].fillna("Uncategorized")

    # Join orders and shipments
    result = pd.merge(
        result,
        shipments,
        on="order_id",
        how="left",
        validate="many_to_one"
    )

    result["status"] = result["status"].fillna("Unknown")
    result["delivery_days"] = result["delivery_days"].fillna(0)

    # Calculate order total
    result["order_total"] = (
        result.groupby("order_id")["total_value"].transform("sum")
    )

    # Delivery delay flag
    result["delivery_delay"] = (
        result["status"].str.lower().eq("delayed")
        | (result["delivery_days"] > 5)
    )

    return result
