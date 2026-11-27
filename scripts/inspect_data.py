import pandas as pd
import numpy as np

csv_path = r'C:\Users\ELSAKR TECH\Downloads\Ecommerce\Ecommerce_Transactions_5M.csv'
print("Loading dataset...")
df = pd.read_csv(csv_path)

print(f"Shape: {df.shape}")
print("\n--- Missing Values Summary ---")
missing = pd.DataFrame({
    'Missing Count': df.isnull().sum(),
    'Missing (%)': (df.isnull().mean() * 100).round(3)
}).sort_values(by='Missing Count', ascending=False)
print(missing)

print("\n--- Duplicate Rows ---")
dup_count = df.duplicated().sum()
print(f"Duplicated rows: {dup_count}")

print("\n--- Numerical Summary ---")
print(df.describe().T)

print("\n--- Categorical Summary ---")
print(df.describe(include=['O', 'object', 'str']).T)

print("\n--- Unique Values Per Categorical Column ---")
for col in ['product_category', 'payment_method', 'city', 'order_status']:
    print(f"\n{col} unique values ({df[col].nunique()}):")
    print(df[col].value_counts(dropna=False))

print("\n--- Product Name Sample & Mapping ---")
prod_cat_map = df.dropna(subset=['product_name', 'product_category']).groupby('product_name')['product_category'].unique()
print(prod_cat_map)

print("\n--- Check Mathematical Relationship: total_amount vs quantity * unit_price * (1 - discount_rate) ---")
valid_calc = df.dropna(subset=['quantity', 'unit_price', 'discount_rate', 'total_amount'])
calc_amount = valid_calc['quantity'] * valid_calc['unit_price'] * (1 - valid_calc['discount_rate'])
diff = (valid_calc['total_amount'] - calc_amount).abs()
print(f"Max abs diff between formula and total_amount: {diff.max():.4f}")
print(f"Mean abs diff: {diff.mean():.4f}")

print("\n--- Check Age & Delivery Days Outliers ---")
print(f"Customer age min: {df['customer_age'].min()}, max: {df['customer_age'].max()}")
print(f"Delivery days min: {df['delivery_days'].min()}, max: {df['delivery_days'].max()}")
print(f"Quantity min: {df['quantity'].min()}, max: {df['quantity'].max()}")
print(f"Discount rate min: {df['discount_rate'].min()}, max: {df['discount_rate'].max()}")
print(f"Unit price min: {df['unit_price'].min()}, max: {df['unit_price'].max()}")
print(f"Total amount min: {df['total_amount'].min()}, max: {df['total_amount'].max()}")

print("\n--- Check Transaction Date Range ---")
print(f"Date min: {df['transaction_date'].dropna().min()}, max: {df['transaction_date'].dropna().max()}")
