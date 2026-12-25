
from fastapi import APIRouter, HTTPException, Query

from services.analytics import generate_analytics
from services.currency_converter import convert_currency

router = APIRouter()


@router.get("/analytics/summary")
def analytics_summary():

    try:
        df = generate_analytics()

        return {
                "total_orders": int(df["order_id"].nunique()),
                "total_revenue": float(df["total_value"].sum()),
                "total_products_sold": int(df["quantity"].sum()),
                "delayed_orders": int(
                    df.loc[df["delivery_delay"], "order_id"].nunique()
                ),
                "category_revenue": {
                    str(k): float(v)
                    for k, v in df.groupby("category")["total_value"].sum().items()
                },
                "revenue_trend": [
                    {
                        "date": str(date),
                        "revenue": float(group["total_value"].sum()),
                        "orders": int(group["order_id"].nunique()),
                        "products_sold": int(group["quantity"].sum()),
                        "delayed_orders": int(
                            group.loc[group["delivery_delay"], "order_id"].nunique()
                        )
                    }
                    for date, group in df.groupby(
                        df["order_date"].dt.strftime("%Y-%m-%d")
                    )
                ],
                "delivery_performance": [
                    {
                        "status": str(k),
                        "orders": int(v)
                    }
                    for k, v in (
                        df.drop_duplicates("order_id")["status"]
                        .value_counts().items()
                    )
                ]
            }
    except Exception as e:
        raise HTTPException(500, str(e))


@router.get("/analytics/currency")
def currency_conversion(
    amount: float = Query(gt=0),
    currency: str = "USD"
):

    try:
        return convert_currency(amount, currency)

    except Exception as e:
        raise HTTPException(400, str(e))

@router.get("/analytics/records")
def get_analytics_records(page: int = 1, page_size: int = 10):
    df = generate_analytics()

    if df.empty:
        return {
            "records": [],
            "total_records": 0,
            "page": page,
            "page_size": page_size
        }

    df["order_date"] = df["order_date"].dt.strftime("%Y-%m-%d")

    records = df[
        [
            "order_id",
            "product_id",
            "order_date",
            "category",
            "status",
            "quantity",
            "total_value",
            "delivery_delay"
        ]
    ]

    total_records = len(records)
    start = (page - 1) * page_size
    end = start + page_size

    return {
        "records": records.iloc[start:end].to_dict(orient="records"),
        "total_records": total_records,
        "page": page,
        "page_size": page_size
    }
@router.get("/analytics/records/all")
def get_all_analytics_records():
    df = generate_analytics()

    if df.empty:
        return []

    df["order_date"] = df["order_date"].dt.strftime("%Y-%m-%d")

    return df[
        [
            "order_id",
            "product_id",
            "order_date",
            "category",
            "status",
            "quantity",
            "total_value",
            "delivery_delay"
        ]
    ].to_dict(orient="records")
