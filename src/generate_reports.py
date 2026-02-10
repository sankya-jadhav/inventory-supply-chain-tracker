import pandas as pd
from datetime import datetime

# Load inventory data
inventory = pd.read_csv(
    "D:/project_Folder/inventory_supply_chain_tracker/data/inventory.csv"
)

# Add report date
inventory["report_date"] = datetime.today().strftime("%Y-%m-%d")

# Daily report
daily_report_path = (
    "D:/project_Folder/inventory_supply_chain_tracker/reports/daily_inventory_report.csv"
)
inventory.to_csv(daily_report_path, index=False)

# Monthly summary
monthly_report = inventory.groupby("category").agg(
    total_stock=("stock_quantity", "sum"),
    avg_reorder_level=("reorder_level", "mean")
).reset_index()

monthly_report_path = (
    "D:/project_Folder/inventory_supply_chain_tracker/reports/monthly_inventory_report.csv"
)
monthly_report.to_csv(monthly_report_path, index=False)

print("Reports generated successfully:")
print("- Daily Inventory Report")
print("- Monthly Inventory Report")
