import pandas as pd
import matplotlib.pyplot as plt

# Load inventory data
inventory = pd.read_csv(
    "D:/project_Folder/inventory_supply_chain_tracker/data/inventory.csv"
)

# Plot stock vs reorder level
plt.figure(figsize=(10, 6))
plt.bar(inventory["item_name"], inventory["stock_quantity"], label="Stock Quantity")
plt.plot(
    inventory["item_name"],
    inventory["reorder_level"],
    color="red",
    marker="o",
    label="Reorder Level"
)

plt.title("Inventory Stock vs Reorder Level")
plt.xlabel("Item Name")
plt.ylabel("Quantity")
plt.legend()
plt.xticks(rotation=30)
plt.tight_layout()

plt.show()
