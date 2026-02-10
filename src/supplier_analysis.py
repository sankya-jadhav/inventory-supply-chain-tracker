import pandas as pd

# Load supplier data
suppliers = pd.read_csv(
    "D:/project_Folder/inventory_supply_chain_tracker/data/suppliers.csv"
)

print("Supplier Lead Time Analysis:\n")

# Define threshold (days)
LEAD_TIME_THRESHOLD = 7

for _, row in suppliers.iterrows():
    supplier_name = row["supplier_name"]
    lead_time = row["lead_time_days"]

    if lead_time > LEAD_TIME_THRESHOLD:
        print(f"DELAY RISK: {supplier_name} (Lead Time: {lead_time} days)")
    else:
        print(f"ON TIME: {supplier_name} (Lead Time: {lead_time} days)")
