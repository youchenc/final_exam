import pandas as pd
import os

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, 'inventory_data.csv')

# Read the CSV file
df = pd.read_csv(csv_path)

# Convert stock_level to numeric, handling non-numeric values
df['stock_level_numeric'] = pd.to_numeric(df['stock_level'], errors='coerce')

# Filter items where stock_level is below reorder_threshold
needs_reorder = df[df['stock_level_numeric'] < df['reorder_threshold']]

# Print results
print("Items that need reordering:\n")
print(f"{'Product ID':<12} {'Category':<15}")
print("-" * 27)

for _, row in needs_reorder.iterrows():
    print(f"{row['product_id']:<12} {row['category']:<15}")

print(f"\nTotal items needing reorder: {len(needs_reorder)}")