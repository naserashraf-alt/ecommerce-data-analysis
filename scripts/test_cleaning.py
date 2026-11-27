import pandas as pd
import numpy as np

csv_path = r'C:\Users\ELSAKR TECH\Downloads\Ecommerce\Ecommerce_Transactions_5M.csv'
print("Reading CSV...")
df = pd.read_csv(csv_path)

initial_shape = df.shape
initial_missing = df.isnull().sum()
initial_duplicates = df.duplicated().sum()

print(f"Initial shape: {initial_shape}")
print(f"Initial duplicates: {initial_duplicates}")

# Drop duplicates
df.drop_duplicates(inplace=True)
shape_after_dedup = df.shape
print(f"Shape after dropping duplicates: {shape_after_dedup}")

# 1. Product Category mapping
prod_cat_map = df.dropna(subset=['product_name', 'product_category']).drop_duplicates(subset=['product_name']).set_index('product_name')['product_category'].to_dict()
missing_cat_before = df['product_category'].isnull().sum()
df['product_category'] = df['product_category'].fillna(df['product_name'].map(prod_cat_map))
missing_cat_after = df['product_category'].isnull().sum()
print(f"Product category missing before: {missing_cat_before}, after mapping: {missing_cat_after}")

# 2. Mathematical reconstruction of pricing fields
# total_amount
m_ta = df['total_amount'].isnull() & df['quantity'].notnull() & df['unit_price'].notnull() & df['discount_rate'].notnull()
df.loc[m_ta, 'total_amount'] = (df.loc[m_ta, 'quantity'] * df.loc[m_ta, 'unit_price'] * (1 - df.loc[m_ta, 'discount_rate'])).round(2)

# unit_price
m_up = df['unit_price'].isnull() & df['quantity'].notnull() & df['discount_rate'].notnull() & df['total_amount'].notnull()
df.loc[m_up, 'unit_price'] = (df.loc[m_up, 'total_amount'] / (df.loc[m_up, 'quantity'] * (1 - df.loc[m_up, 'discount_rate']))).round(2)

# discount_rate
m_dr = df['discount_rate'].isnull() & df['quantity'].notnull() & df['unit_price'].notnull() & df['total_amount'].notnull()
df.loc[m_dr, 'discount_rate'] = (1 - (df.loc[m_dr, 'total_amount'] / (df.loc[m_dr, 'quantity'] * df.loc[m_dr, 'unit_price']))).round(2)

# quantity
m_qty = df['quantity'].isnull() & df['unit_price'].notnull() & df['discount_rate'].notnull() & df['total_amount'].notnull()
df.loc[m_qty, 'quantity'] = (df.loc[m_qty, 'total_amount'] / (df.loc[m_qty, 'unit_price'] * (1 - df.loc[m_qty, 'discount_rate']))).round()

print("After math reconstruction, remaining missing in financial cols:")
print(df[['quantity', 'unit_price', 'discount_rate', 'total_amount']].isnull().sum())

# Product-level median price for remaining unit_price
prod_median_price = df.groupby('product_name')['unit_price'].median()
df['unit_price'] = df['unit_price'].fillna(df['product_name'].map(prod_median_price))
cat_median_price = df.groupby('product_category')['unit_price'].median()
df['unit_price'] = df['unit_price'].fillna(df['product_category'].map(cat_median_price))
df['unit_price'] = df['unit_price'].fillna(df['unit_price'].median())

# Mode for discount_rate (0.0)
df['discount_rate'] = df['discount_rate'].fillna(0.0)

# Mode for quantity (median / mode = 3.0)
df['quantity'] = df['quantity'].fillna(df['quantity'].median())

# Recalculate total_amount where still null
m_ta_rem = df['total_amount'].isnull()
df.loc[m_ta_rem, 'total_amount'] = (df.loc[m_ta_rem, 'quantity'] * df.loc[m_ta_rem, 'unit_price'] * (1 - df.loc[m_ta_rem, 'discount_rate'])).round(2)

# Product name & category fallback
df['product_category'] = df['product_category'].fillna('Other')
df['product_name'] = df['product_name'].fillna('Unknown Product')

# Age & delivery days imputation
age_median = df['customer_age'].median()
df['customer_age'] = df['customer_age'].fillna(age_median)

deliv_median = df.groupby('city')['delivery_days'].transform('median')
df['delivery_days'] = df['delivery_days'].fillna(deliv_median).fillna(df['delivery_days'].median())

# Categorical columns imputation with mode
for col in ['payment_method', 'city', 'order_status']:
    mode_val = df[col].mode()[0]
    df[col] = df[col].fillna(mode_val)

# Transaction date: check count of missing
print(f"Missing transaction_date: {df['transaction_date'].isnull().sum()}")
# Drop rows where transaction_date is null (since temporal reference is critical for time-series)
df.dropna(subset=['transaction_date'], inplace=True)

# Customer ID
df['customer_id'] = df['customer_id'].fillna(-1).astype('int64')

# Data types conversion
df['transaction_date'] = pd.to_datetime(df['transaction_date'])
df['customer_age'] = df['customer_age'].astype('int32')
df['delivery_days'] = df['delivery_days'].astype('int32')
df['quantity'] = df['quantity'].astype('int32')

print("\n--- Final Cleaning Verification ---")
print("Missing values after cleaning:")
print(df.isnull().sum())
print(f"Final shape: {df.shape}")
print(df.dtypes)
print(f"Date range: {df['transaction_date'].min()} to {df['transaction_date'].max()}")
