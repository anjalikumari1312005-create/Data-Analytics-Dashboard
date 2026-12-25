
from services.analytics import generate_analytics

df = generate_analytics()

print("\n========== JOINED DATASET ==========")
print(df.to_string(index=False))

print("\n========== SUMMARY ==========")

print("Total Orders:", df["order_id"].nunique())

print("Total Revenue:", df["total_value"].sum())

print("Total Products Sold:", df["quantity"].sum())

print(
    "Delayed Orders:",
    df.loc[df["delivery_delay"], "order_id"].nunique()
)

print("\n========== CATEGORY REVENUE ==========")

print(
    df.groupby("category")["total_value"].sum()
)
