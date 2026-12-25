
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_products():

    file_path = DATA_DIR / "Products.csv"

    df = pd.read_csv(file_path)

    df.columns = df.columns.str.strip().str.lower()

    df = df.rename(columns={
        "productid": "product_id",
        "productname": "product_name"
    })

    required_columns = [
        "product_id", "product_name", "category"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing CSV column: {column}")

    df["product_id"] = df["product_id"].astype("string").str.strip()

    # Clean missing and blank product names
    df["product_name"] = (
        df["product_name"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
        .replace("", "Unknown")
    )

    # Clean missing and blank categories
    df["category"] = (
        df["category"]
        .fillna("Uncategorized")
        .astype(str)
        .str.strip()
        .replace("", "Uncategorized")
    )

    # Remove duplicate product IDs
    df = df.drop_duplicates(subset=["product_id"], keep="first")

    return df
