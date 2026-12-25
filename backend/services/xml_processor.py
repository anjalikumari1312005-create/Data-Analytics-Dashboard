
import pandas as pd
from pathlib import Path
from lxml import etree

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_shipments():

    file_path = DATA_DIR / "Shipment.xml"

    parser = etree.XMLParser(
        resolve_entities=False,
        no_network=True
    )

    tree = etree.parse(str(file_path), parser)

    root = tree.getroot()

    shipments = []

    for shipment in root.findall("shipment"):

        delivery_days = pd.to_numeric(
            shipment.findtext("delivery_days"),
            errors="coerce"
        )

        shipments.append({
            "shipment_id": shipment.findtext("shipment_id"),
            "order_id": shipment.findtext("order_id"),
            "delivery_days": delivery_days,
            "status": shipment.findtext("status")
        })

    df = pd.DataFrame(shipments)

    if not df.empty:
        # Handle missing and blank shipment statuses
        df["status"] = (
            df["status"]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
            .replace("", "Unknown")
        )
        df["delivery_days"] = df["delivery_days"].fillna(0)

    return df
