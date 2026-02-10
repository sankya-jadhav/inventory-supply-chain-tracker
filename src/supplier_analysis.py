import sqlite3
import pandas as pd

# Connect to SQLite database
conn = sqlite3.connect(
    "D:/project_Folder/inventory_supply_chain_tracker/data/inventory.db"
)

# Read supplier data from SQLite
suppliers = pd.read_sql(
    "SELECT supplier_name, lead_time_days FROM suppliers",
    conn
)

conn.close()

print("Supplier Lead Time Analysis:\n")

LEAD_TIME_THRESHOLD = 7

for _, row in suppliers.iterrows():
    if row["lead_time_days"] > LEAD_TIME_THRESHOLD:
        print(
            f"DELAY RISK: {row['supplier_name']} "
            f"(Lead Time: {row['lead_time_days']} days)"
        )
    else:
        print(
            f"ON TIME: {row['supplier_name']} "
            f"(Lead Time: {row['lead_time_days']} days)"
        )
