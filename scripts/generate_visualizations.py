import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go

# Set style
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['axes.edgecolor'] = '#cccccc'
plt.rcParams['axes.linewidth'] = 0.8

output_dir = r'C:\Users\ELSAKR TECH\.gemini\antigravity\scratch\ecommerce_data_analysis\output\visualizations'
plotly_dir = r'C:\Users\ELSAKR TECH\.gemini\antigravity\scratch\ecommerce_data_analysis\output\plotly_charts'
os.makedirs(output_dir, exist_ok=True)
os.makedirs(plotly_dir, exist_ok=True)

csv_path = r'C:\Users\ELSAKR TECH\Downloads\Ecommerce\Ecommerce_Transactions_5M.csv'
print("Loading data...")
df = pd.read_csv(csv_path)

# Cleaning pipeline
print("Cleaning data...")
df.drop_duplicates(inplace=True)

# 1. Product Category mapping
prod_cat_map = df.dropna(subset=['product_name', 'product_category']).drop_duplicates(subset=['product_name']).set_index('product_name')['product_category'].to_dict()
df['product_category'] = df['product_category'].fillna(df['product_name'].map(prod_cat_map))

# 2. Math reconstruction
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

# Filter out 'Other' for category-level charts to keep them clean
df_cat = df[df['product_category'] != 'Other']

# ==========================================
# A. PANDAS VISUALIZATIONS (4 charts)
# ==========================================
print("Generating Pandas charts...")

# 1. Total Sales by Product Category (Horizontal Bar Chart)
fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
cat_rev_m = (df_cat.groupby('product_category')['total_amount'].sum() / 1e6).sort_values()
cat_rev_m.plot(kind='barh', ax=ax, color='#1f77b4', edgecolor='#0f4c81', width=0.7)
ax.set_title('Total Sales Revenue by Product Category\n(Pandas Visualization)', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Total Revenue (Million EGP)', fontsize=12, labelpad=10)
ax.set_ylabel('Product Category', fontsize=12)
for i, v in enumerate(cat_rev_m):
    ax.text(v + 1000, i, f"{v:,.1f} M", va='center', fontsize=10, fontweight='bold', color='#333333')
ax.set_xlim(0, cat_rev_m.max() * 1.15)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'pandas_1_category_revenue.png'))
plt.close()

# 2. Monthly Revenue Trend Line Chart
fig, ax = plt.subplots(figsize=(12, 6), dpi=300)
monthly_rev = df.set_index('transaction_date').resample('ME')['total_amount'].sum() / 1e6
monthly_rev.plot(kind='line', ax=ax, color='#e74c3c', linewidth=2.5, marker='o', markersize=5)
ax.set_title('Monthly Revenue Trend (2022 - 2025)\n(Pandas Visualization)', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Transaction Date (Month-Year)', fontsize=12, labelpad=10)
ax.set_ylabel('Total Revenue (Million EGP)', fontsize=12, labelpad=10)
ax.axhline(monthly_rev.mean(), color='#2c3e50', linestyle='--', alpha=0.7, label=f'Monthly Average: {monthly_rev.mean():,.1f}M EGP')
ax.legend(frameon=True, facecolor='white', framealpha=0.9)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'pandas_2_monthly_trend.png'))
plt.close()

# 3. Total Units Sold per Product Category
fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
cat_qty = (df_cat.groupby('product_category')['quantity'].sum() / 1e3).sort_values(ascending=False)
cat_qty.plot(kind='bar', ax=ax, color='#27ae60', edgecolor='#1e8449', width=0.65)
ax.set_title('Total Units Sold by Product Category\n(Pandas Visualization)', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Product Category', fontsize=12, labelpad=10)
ax.set_ylabel('Units Sold (Thousands)', fontsize=12, labelpad=10)
ax.tick_params(axis='x', rotation=30)
for i, v in enumerate(cat_qty):
    ax.text(i, v + 40, f"{v:,.0f}K", ha='center', fontsize=9.5, fontweight='bold')
ax.set_ylim(0, cat_qty.max() * 1.12)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'pandas_3_category_quantity.png'))
plt.close()

# 4. Customer Age Distribution Histogram
fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
df['customer_age'].plot(kind='hist', bins=26, ax=ax, color='#8e44ad', edgecolor='white', alpha=0.85)
ax.set_title('Customer Age Distribution\n(Pandas Visualization)', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Customer Age (Years)', fontsize=12, labelpad=10)
ax.set_ylabel('Number of Transactions', fontsize=12, labelpad=10)
ax.axvline(df['customer_age'].median(), color='#e67e22', linestyle='-', linewidth=2, label=f'Median Age: {df["customer_age"].median():.0f}')
ax.legend(frameon=True)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'pandas_4_age_histogram.png'))
plt.close()

# ==========================================
# B. SEABORN VISUALIZATIONS (5 charts)
# ==========================================
print("Generating Seaborn charts...")

# 1. Order Status Count Plot
fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
status_order = ['Delivered', 'Shipped', 'Processing', 'Cancelled', 'Returned']
palette = ['#2ecc71', '#3498db', '#f39c12', '#e74c3c', '#9b59b6']
sns.countplot(data=df, x='order_status', order=status_order, palette=palette, ax=ax, edgecolor='black', linewidth=0.5)
ax.set_title('Fulfillment & Order Status Breakdown\n(Seaborn Visualization)', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Order Status', fontsize=12, labelpad=10)
ax.set_ylabel('Order Count', fontsize=12, labelpad=10)
total_orders = len(df)
for p in ax.patches:
    h = p.get_height()
    pct = (h / total_orders) * 100
    ax.annotate(f'{h:,.0f}\n({pct:.1f}%)', (p.get_x() + p.get_width() / 2., h / 2),
                ha='center', va='center', fontsize=10, fontweight='bold', color='white')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'seaborn_1_order_status_count.png'))
plt.close()

# 2. Customer Age Distribution with KDE
fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
sns.histplot(df['customer_age'], bins=30, kde=True, color='#16a085', ax=ax, edgecolor='white', alpha=0.6, stat='density')
ax.set_title('Customer Age Density Distribution with KDE Curve\n(Seaborn Visualization)', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Customer Age (Years)', fontsize=12, labelpad=10)
ax.set_ylabel('Density', fontsize=12, labelpad=10)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'seaborn_2_age_kde.png'))
plt.close()

# 3. Average Order Value (AOV) by Category
fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
cat_aov_df = df_cat.groupby('product_category')['total_amount'].mean().reset_index()
cat_aov_df = cat_aov_df.sort_values(by='total_amount', ascending=False)
sns.barplot(data=cat_aov_df, x='product_category', y='total_amount', palette='mako', ax=ax, edgecolor='black', linewidth=0.5)
ax.set_title('Average Order Value (AOV) by Product Category\n(Seaborn Visualization)', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Product Category', fontsize=12, labelpad=10)
ax.set_ylabel('Average Order Value (EGP)', fontsize=12, labelpad=10)
ax.tick_params(axis='x', rotation=30)
for p in ax.patches:
    h = p.get_height()
    ax.annotate(f'{h:,.0f} EGP', (p.get_x() + p.get_width() / 2., h + 1200),
                ha='center', va='bottom', fontsize=9.5, fontweight='bold')
ax.set_ylim(0, cat_aov_df['total_amount'].max() * 1.15)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'seaborn_3_category_aov_barplot.png'))
plt.close()

# 4. Correlation Heatmap
fig, ax = plt.subplots(figsize=(9, 7), dpi=300)
num_cols = ['quantity', 'unit_price', 'discount_rate', 'total_amount', 'customer_age', 'delivery_days']
corr = df[num_cols].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.3f', vmin=-1, vmax=1, cbar=True, ax=ax,
            square=True, linewidths=0.5, annot_kws={"size": 10, "weight": "bold"})
ax.set_title('Correlation Matrix of Numerical Features\n(Seaborn Visualization)', fontsize=14, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'seaborn_4_correlation_heatmap.png'))
plt.close()

# 5. Box Plot of Transaction Amount by Payment Method (Sampled 50,000 to keep visualization sharp and performant)
fig, ax = plt.subplots(figsize=(11, 6), dpi=300)
sample_df = df.sample(50000, random_state=42)
sns.boxplot(data=sample_df, x='payment_method', y='total_amount', palette='Set2', ax=ax, showfliers=False)
ax.set_title('Distribution of Transaction Amounts across Payment Methods\n(Seaborn Visualization - Interquartile Range)', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Payment Method', fontsize=12, labelpad=10)
ax.set_ylabel('Total Transaction Amount (EGP)', fontsize=12, labelpad=10)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'seaborn_5_payment_distribution_boxplot.png'))
plt.close()

# ==========================================
# C. PLOTLY VISUALIZATIONS (5 charts)
# ==========================================
print("Generating Plotly charts...")

# 1. Interactive Bar Chart: Sales & Orders by City
city_df = df.groupby('city').agg(
    Total_Sales=('total_amount', 'sum'),
    Order_Count=('transaction_id', 'count'),
    Avg_Order_Value=('total_amount', 'mean')
).reset_index()
city_df['Total_Sales_M'] = (city_df['Total_Sales'] / 1e6).round(2)
city_df['Avg_Order_Value'] = city_df['Avg_Order_Value'].round(2)
city_df = city_df.sort_values(by='Total_Sales_M', ascending=False)

fig1 = px.bar(
    city_df,
    x='city',
    y='Total_Sales_M',
    color='Avg_Order_Value',
    color_continuous_scale='Viridis',
    labels={'city': 'Governorate / City', 'Total_Sales_M': 'Total Sales (Million EGP)', 'Avg_Order_Value': 'AOV (EGP)'},
    title='Total Sales Revenue and Average Order Value Across Egyptian Cities',
    text='Total_Sales_M'
)
fig1.update_traces(texttemplate='%{text:,.1f}M', textposition='outside')
fig1.update_layout(title_font_size=16, xaxis_tickangle=-30, template='plotly_white')
fig1.write_html(os.path.join(plotly_dir, 'plotly_1_city_sales.html'))
fig1.write_image(os.path.join(output_dir, 'plotly_1_city_sales.png'), width=1100, height=600, scale=2)

# 2. Interactive Line Chart: Monthly Revenue with Range Slider
monthly_p = df.set_index('transaction_date').resample('ME')['total_amount'].agg(['sum', 'count']).reset_index()
monthly_p['Revenue_M'] = (monthly_p['sum'] / 1e6).round(2)
monthly_p['Month_Str'] = monthly_p['transaction_date'].dt.strftime('%b %Y')

fig2 = px.line(
    monthly_p,
    x='transaction_date',
    y='Revenue_M',
    markers=True,
    labels={'transaction_date': 'Timeline', 'Revenue_M': 'Monthly Revenue (Million EGP)'},
    title='Monthly E-Commerce Revenue Trajectory (2022-2025) with Time Range Controls'
)
fig2.update_xaxes(
    rangeslider_visible=True,
    rangeselector=dict(
        buttons=list([
            dict(count=6, label="6m", step="month", stepmode="backward"),
            dict(count=1, label="1y", step="year", stepmode="backward"),
            dict(count=2, label="2y", step="year", stepmode="backward"),
            dict(step="all", label="All")
        ])
    )
)
fig2.update_layout(title_font_size=16, template='plotly_white')
fig2.write_html(os.path.join(plotly_dir, 'plotly_2_monthly_trend_slider.html'))
fig2.write_image(os.path.join(output_dir, 'plotly_2_monthly_trend_slider.png'), width=1100, height=600, scale=2)

# 3. Interactive Donut Chart: Payment Method Market Share
pay_df = df.groupby('payment_method')['total_amount'].sum().reset_index()
pay_df['Sales_M'] = (pay_df['total_amount'] / 1e6).round(2)

fig3 = px.pie(
    pay_df,
    names='payment_method',
    values='Sales_M',
    hole=0.45,
    title='Payment Method Revenue Market Share',
    color_discrete_sequence=px.colors.qualitative.Pastel
)
fig3.update_traces(textinfo='percent+label', textposition='inside')
fig3.update_layout(title_font_size=16, template='plotly_white')
fig3.write_html(os.path.join(plotly_dir, 'plotly_3_payment_pie.html'))
fig3.write_image(os.path.join(output_dir, 'plotly_3_payment_pie.png'), width=900, height=600, scale=2)

# 4. Interactive Scatter Plot: Quantity vs Total Amount (Sample 10,000 records)
sample_10k = df_cat.sample(10000, random_state=42)
fig4 = px.scatter(
    sample_10k,
    x='quantity',
    y='total_amount',
    color='product_category',
    opacity=0.6,
    hover_data=['product_name', 'unit_price', 'discount_rate', 'city'],
    labels={'quantity': 'Purchased Quantity (Units)', 'total_amount': 'Total Transaction Amount (EGP)', 'product_category': 'Category'},
    title='Transaction Value vs. Purchased Quantity Across Product Categories (10,000 Sample Orders)'
)
fig4.update_layout(title_font_size=16, template='plotly_white')
fig4.write_html(os.path.join(plotly_dir, 'plotly_4_quantity_vs_total_scatter.html'))
fig4.write_image(os.path.join(output_dir, 'plotly_4_quantity_vs_total_scatter.png'), width=1100, height=600, scale=2)

# 5. Interactive Sunburst Chart: Category -> Top Products -> Sales
sun_df = df_cat.groupby(['product_category', 'product_name'])['total_amount'].sum().reset_index()
sun_df['Sales_M'] = (sun_df['total_amount'] / 1e6).round(2)

fig5 = px.sunburst(
    sun_df,
    path=['product_category', 'product_name'],
    values='Sales_M',
    title='Hierarchical Product Portfolio Revenue Breakdown (Category to Product)',
    color='Sales_M',
    color_continuous_scale='Blues'
)
fig5.update_layout(title_font_size=16)
fig5.write_html(os.path.join(plotly_dir, 'plotly_5_category_sunburst.html'))
fig5.write_image(os.path.join(output_dir, 'plotly_5_category_sunburst.png'), width=950, height=700, scale=2)

print("All visualizations successfully created and saved!")
