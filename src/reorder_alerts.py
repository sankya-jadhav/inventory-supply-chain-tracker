import sqlite3
import pandas as pd

# Connect to SQLite database
conn = sqlite3.connect(
    "D:/project_Folder/inventory_supply_chain_tracker/data/inventory.db"
)

# Read inventory data from SQLite
query = """
SELECT item_name, stock_quantity, reorder_level
FROM inventory
"""

inventory = pd.read_sql(query, conn)
conn.close()

print("Inventory Reorder Status:\n")

for _, row in inventory.iterrows():
    if row["stock_quantity"] <= row["reorder_level"]:
        print(
            f"REORDER REQUIRED: {row['item_name']} "
            f"(Stock: {row['stock_quantity']})"
        )
    else:
        print(
            f"Stock OK: {row['item_name']} "
            f"(Stock: {row['stock_quantity']})"
        )
