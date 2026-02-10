import sqlite3
import pandas as pd

conn = sqlite3.connect(
    "D:/project_Folder/inventory_supply_chain_tracker/data/inventory.db"
)

inventory = pd.read_csv("D:/project_Folder/inventory_supply_chain_tracker/data/inventory.csv")
suppliers = pd.read_csv("D:/project_Folder/inventory_supply_chain_tracker/data/suppliers.csv")

inventory.to_sql("inventory", conn, if_exists="replace", index=False)
suppliers.to_sql("suppliers", conn, if_exists="replace", index=False)

conn.close()

print("SQLite database created and data loaded successfully.")
