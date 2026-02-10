import pandas as pd

# Load inventory data
inventory = pd.read_csv("D:/project_Folder/inventory_supply_chain_tracker/data/inventory.csv")

print(" Inventory Reorder Status:\n")

for _, row in inventory.iterrows():
    item_name = row["item_name"]
    stock = row["stock_quantity"]
    reorder_level = row["reorder_level"]

    if stock <= reorder_level:
        print(f"REORDER REQUIRED: {item_name} (Stock: {stock})")
    else:
        print(f"Stock OK: {item_name} (Stock: {stock})")
