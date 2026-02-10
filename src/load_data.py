import pandas as pd

# Load CSV files
inventory = pd.read_csv("D:/project_Folder/inventory_supply_chain_tracker/data/inventory.csv")
suppliers = pd.read_csv("D:/project_Folder/inventory_supply_chain_tracker/data/suppliers.csv")
transactions = pd.read_csv("D:/project_Folder/inventory_supply_chain_tracker/data/transactions.csv")

# Display data
print("Inventory Data:")
print(inventory, "\n")

print("Suppliers Data:")
print(suppliers, "\n")

print("Transactions Data:")
print(transactions)
