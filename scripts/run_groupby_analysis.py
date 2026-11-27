import pandas as pd
import numpy as np

csv_path = r'C:\Users\ELSAKR TECH\Downloads\Ecommerce\Ecommerce_Transactions_5M.csv'
print("Loading & cleaning data...")
df = pd.read_csv(csv_path)
df.drop_duplicates(inplace=True)

# Product category mapping
prod_cat_map = df.dropna(subset=['product_name', 'product_category']).drop_duplicates(subset=['product_name']).set_index('product_name')['product_category'].to_dict()
df['product_category'] = df['product_category'].fillna(df['product_name'].map(prod_cat_map))

# Math reconstruction
m_ta = df['total_amount'].isnull() & df['quantity'].notnull() & df['unit_price'].notnull() & df['discount_rate'].notnull()
df.loc[m_ta, 'total_amount'] = (df.loc[m_ta, 'quantity'] * df.loc[m_ta, 'unit_price'] * (1 - df.loc[m_ta, 'discount_rate'])).round(2)

m_up = df['unit_price'].isnull() & df['quantity'].notnull() & df['discount_rate'].notnull() & df['total_amount'].notnull()
df.loc[m_up, 'unit_price'] = (df.loc[m_up, 'total_amount'] / (df.loc[m_up, 'quantity'] * (1 - df.loc[m_up, 'discount_rate']))).round(2)

m_dr = df['discount_rate'].isnull() & df['quantity'].notnull() & df['unit_price'].notnull() & df['total_amount'].notnull()
df.loc[m_dr, 'discount_rate'] = (1 - (df.loc[m_dr, 'total_amount'] / (df.loc[m_dr, 'quantity'] * df.loc[m_dr, 'unit_price']))).round(2)

m_qty = df['quantity'].isnull() & df['unit_price'].notnull() & df['discount_rate'].notnull() & df['total_amount'].notnull()
df.loc[m_qty, 'quantity'] = (df.loc[m_qty, 'total_amount'] / (df.loc[m_qty, 'unit_price'] * (1 - df.loc[m_qty, 'discount_rate']))).round()

prod_median_price = df.groupby('product_name')['unit_price'].median()
df['unit_price'] = df['unit_price'].fillna(df['product_name'].map(prod_median_price)).fillna(df['unit_price'].median())
df['discount_rate'] = df['discount_rate'].fillna(0.0)
df['quantity'] = df['quantity'].fillna(df['quantity'].median())

m_ta_rem = df['total_amount'].isnull()
df.loc[m_ta_rem, 'total_amount'] = (df.loc[m_ta_rem, 'quantity'] * df.loc[m_ta_rem, 'unit_price'] * (1 - df.loc[m_ta_rem, 'discount_rate'])).round(2)

df['product_category'] = df['product_category'].fillna('Other')
df['product_name'] = df['product_name'].fillna('Unknown Product')
df['customer_age'] = df['customer_age'].fillna(df['customer_age'].median()).astype(int)

deliv_median = df.groupby('city')['delivery_days'].transform('median')
df['delivery_days'] = df['delivery_days'].fillna(deliv_median).fillna(df['delivery_days'].median()).astype(int)

for col in ['payment_method', 'city', 'order_status']:
    df[col] = df[col].fillna(df[col].mode()[0])

df.dropna(subset=['transaction_date'], inplace=True)
df['transaction_date'] = pd.to_datetime(df['transaction_date'])
df['customer_id'] = df['customer_id'].fillna(-1).astype('int64')

print(f"Data cleaned. Records: {len(df):,}")

print("\n" + "="*50)
print("1. TOTAL SALES AMOUNT BY PRODUCT CATEGORY")
print("="*50)
cat_sales = df.groupby('product_category')['total_amount'].agg(['sum', 'count', 'mean']).rename(columns={'sum': 'Total Sales', 'count': 'Order Count', 'mean': 'Avg Order Value'})
cat_sales['Sales Share (%)'] = (cat_sales['Total Sales'] / df['total_amount'].sum() * 100).round(2)
cat_sales['Total Sales (M EGP)'] = (cat_sales['Total Sales'] / 1e6).round(2)
cat_sales = cat_sales.sort_values(by='Total Sales', ascending=False)
print(cat_sales[['Total Sales (M EGP)', 'Sales Share (%)', 'Order Count', 'Avg Order Value']])

print("\n" + "="*50)
print("2. TOTAL SALES AMOUNT BY CITY")
print("="*50)
city_sales = df.groupby('city')['total_amount'].agg(['sum', 'count', 'mean']).rename(columns={'sum': 'Total Sales', 'count': 'Order Count', 'mean': 'Avg Order Value'})
city_sales['Sales Share (%)'] = (city_sales['Total Sales'] / df['total_amount'].sum() * 100).round(2)
city_sales['Total Sales (M EGP)'] = (city_sales['Total Sales'] / 1e6).round(2)
city_sales = city_sales.sort_values(by='Total Sales', ascending=False)
print(city_sales[['Total Sales (M EGP)', 'Sales Share (%)', 'Order Count', 'Avg Order Value']])

print("\n" + "="*50)
print("3. AVERAGE TRANSACTION AMOUNT BY PAYMENT METHOD")
print("="*50)
pay_stats = df.groupby('payment_method')['total_amount'].agg(['mean', 'median', 'std', 'sum', 'count'])
pay_stats['Total Sales (M EGP)'] = (pay_stats['sum'] / 1e6).round(2)
pay_stats['Avg Transaction'] = pay_stats['mean'].round(2)
print(pay_stats[['Avg Transaction', 'median', 'Total Sales (M EGP)', 'count']])

print("\n" + "="*50)
print("4. TOTAL QUANTITY SOLD BY PRODUCT CATEGORY")
print("="*50)
cat_qty = df.groupby('product_category')['quantity'].agg(['sum', 'mean']).sort_values(by='sum', ascending=False)
cat_qty['Qty Share (%)'] = (cat_qty['sum'] / df['quantity'].sum() * 100).round(2)
print(cat_qty)

print("\n" + "="*50)
print("5. AVERAGE CUSTOMER AGE IN EACH CITY")
print("="*50)
city_age = df.groupby('city')['customer_age'].agg(['mean', 'median', 'min', 'max']).sort_values(by='mean', ascending=False)
print(city_age.round(2))

print("\n" + "="*50)
print("6. DISTRIBUTION OF ORDER STATUSES")
print("="*50)
status_dist = pd.DataFrame({
    'Order Count': df['order_status'].value_counts(),
    'Percentage (%)': (df['order_status'].value_counts(normalize=True) * 100).round(2)
})
print(status_dist)

print("\n" + "="*50)
print("7. AVERAGE ORDER VALUE (AOV) BY PRODUCT CATEGORY")
print("="*50)
cat_aov = df.groupby('product_category')['total_amount'].agg(['mean', 'median']).sort_values(by='mean', ascending=False)
print(cat_aov.round(2))

print("\n" + "="*50)
print("8. ADDITIONAL INSIGHTS: YEARLY REVENUE & ORDERS")
print("="*50)
df['year'] = df['transaction_date'].dt.year
yearly = df.groupby('year')['total_amount'].agg(['sum', 'count', 'mean'])
yearly['Total Sales (M EGP)'] = (yearly['sum'] / 1e6).round(2)
print(yearly[['Total Sales (M EGP)', 'count', 'mean']])

print("\n" + "="*50)
print("9. DELIVERY DAYS BY ORDER STATUS & CITY")
print("="*50)
deliv_city = df.groupby('city')['delivery_days'].mean().sort_values()
print("Avg delivery days by city:")
print(deliv_city.round(2))
