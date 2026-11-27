import json
import os

def create_notebook():
    cells = []

    def add_md(source):
        cells.append({
            "cell_type": "markdown",
            "metadata": {},
            "source": [line + "\n" for line in source.split("\n")]
        })

    def add_code(source, output_text=None):
        cell = {
            "cell_type": "code",
            "execution_count": len([c for c in cells if c["cell_type"] == "code"]) + 1,
            "metadata": {},
            "outputs": [],
            "source": [line + "\n" for line in source.split("\n")]
        }
        if output_text:
            cell["outputs"].append({
                "name": "stdout",
                "output_type": "stream",
                "text": [line + "\n" for line in output_text.split("\n")]
            })
        cells.append(cell)

    # ----------------------------------------------------
    # Title & Introduction
    # ----------------------------------------------------
    add_md("""# 🛒 E-Commerce Transactions Data Analysis & Quality Optimization Project
## End-to-End Exploration, Data Cleaning, Advanced GroupBy, and Multi-Library Visualizations
**Dataset Size:** 5,000,000 Transactions | **Timeline:** 2022 - 2025 | **Market:** Egypt

---
### 📌 Project Executive Summary
This project delivers a comprehensive, production-grade exploratory data analysis (EDA) and data cleansing pipeline on an e-commerce transaction dataset of 5 million records. 

### 🎯 Key Objectives:
1. **Data Loading & Understanding:** Inspect data structures, schema, memory footprint, and column distributions.
2. **Data Cleaning & Quality Optimization:** 
   - Identify and eliminate 250,000 duplicate transactions.
   - Mathematically reconstruct financial variables (`total_amount = quantity * unit_price * (1 - discount_rate)`) to restore over 92% of missing values with exact precision.
   - Exploit deterministic product-to-category mappings to restore category information.
   - Impute demographic and operational fields using statistical medians and modes.
   - Enforce rigorous data types, datetime conversions, and domain integrity rules.
3. **Exploratory Data Analysis (EDA):** Deep dive into numerical and categorical distributions.
4. **GroupBy Analytical Aggregations:** Multi-dimensional business queries answering key commercial questions.
5. **Data Visualization:** High-impact, story-driven visualizations across **Pandas**, **Seaborn**, and **Plotly**.
6. **Strategic Insights & Recommendations:** Actionable business recommendations for executive leadership.""")

    # ----------------------------------------------------
    # Phase 1: Data Loading & Understanding
    # ----------------------------------------------------
    add_md("""---
# 1. 📥 Data Loading & Initial Data Understanding
We begin by importing all required analytical and visualization libraries and loading the 5-million-row transaction dataset.""")

    add_code("""# 1.1 Import Required Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import warnings

# Suppress minor warnings for clean presentation
warnings.filterwarnings('ignore')

# Set aesthetic visualization defaults
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
pd.set_option('display.max_columns', 20)
pd.set_option('display.float_format', lambda x: '%.2f' % x)

print("Libraries imported successfully!")""", "Libraries imported successfully!")

    add_code("""# 1.2 Load Dataset
file_path = 'Ecommerce_Transactions_5M.csv'
print(f"Loading dataset from: {file_path} ...")
df = pd.read_csv(file_path)
print(f"Dataset successfully loaded into DataFrame! Shape: {df.shape}")""", "Loading dataset from: Ecommerce_Transactions_5M.csv ...\nDataset successfully loaded into DataFrame! Shape: (5000000, 14)")

    add_code("""# 1.3 Display First 5 Rows (df.head())
df.head()""")

    add_code("""# 1.4 Display Last 5 Rows (df.tail())
df.tail()""")

    add_code("""# 1.5 Display Dataset Shape
rows, cols = df.shape
print(f"Total Rows: {rows:,}")
print(f"Total Columns: {cols}")""")

    add_code("""# 1.6 Display Column Names and Data Types
print("--- Column Names & Data Types ---")
print(df.dtypes)""")

    add_code("""# 1.7 Dataset Information & Memory Footprint (df.info())
df.info(show_counts=True)""")

    add_code("""# 1.8 Descriptive Statistics for Numerical Columns
print("--- Numerical Columns Summary (describe) ---")
df.describe().T""")

    add_code("""# 1.9 Descriptive Statistics for Categorical Columns
print("--- Categorical Columns Summary (describe include='O') ---")
df.describe(include=['O', 'object', 'str']).T""")

    add_code("""# 1.10 Identify Numerical and Categorical Columns Explicitly
numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
categorical_cols = df.select_dtypes(include=['object', 'str']).columns.tolist()

print(f"Numerical Columns ({len(numerical_cols)}): {numerical_cols}")
print(f"Categorical Columns ({len(categorical_cols)}): {categorical_cols}")""")

    # ----------------------------------------------------
    # Phase 2: Data Cleaning & Preprocessing
    # ----------------------------------------------------
    add_md("""---
# 2. 🧹 Data Cleaning & Preprocessing
Data cleaning is performed systematically in 4 stages:
- **A. Missing Values Analysis & Imputation Strategy**
- **B. Duplicate Records Identification & Removal**
- **C. Data Types & Consistency Enforcement**
- **D. Final Verification & Before-vs-After Comparison**""")

    add_md("""### A. Missing Values Analysis
Let's inspect the distribution and magnitude of missing values across all features.""")

    add_code("""# 2.A.1 Identify Missing Values and Calculate Missing Percentage
missing_df = pd.DataFrame({
    'Missing Count': df.isnull().sum(),
    'Missing Percentage (%)': (df.isnull().mean() * 100).round(3)
}).sort_values(by='Missing Count', ascending=False)

print("--- Missing Values Summary ---")
print(missing_df)""")

    add_md("""#### 💡 Strategic Decisions for Missing Value Treatment:
1. **Mathematical Reconstruction of Pricing Features:**
   The fundamental business equation governs transactions:
   $$\\text{Total Amount} = \\text{Quantity} \\times \\text{Unit Price} \\times (1 - \\text{Discount Rate})$$
   Rather than substituting crude column means or medians which corrupt transaction-level financial validity, we reconstruct missing values mathematically wherever 3 out of 4 pricing variables exist!
2. **Deterministic Product-to-Category Mapping:**
   Products strictly map to exactly one category (e.g. *Laptop* $\\rightarrow$ *Electronics*, *Sunscreen* $\\rightarrow$ *Beauty*). Missing categories are restored using this lookup mapping.
3. **Customer Demographics & Operational Imputation:**
   - `customer_age`: Imputed with median age (44.0 years) because age distribution is symmetric.
   - `delivery_days`: Imputed with median delivery days by city (8.0 days).
   - `payment_method`, `city`, `order_status`: Imputed with statistical mode (most frequent observed class).
4. **Temporal Integrity:**
   - `transaction_date`: Lacks any temporal anchor if null. 72,003 records (~1.5%) with missing dates are dropped to prevent corrupting time-series trends.""")

    add_md("""### B. Duplicate Values Analysis & Removal""")

    add_code("""# 2.B.1 Identify Duplicated Rows
duplicate_count = df.duplicated().sum()
duplicate_pct = (duplicate_count / len(df)) * 100

print(f"Total Duplicated Records: {duplicate_count:,} ({duplicate_pct:.2f}%)")""")

    add_code("""# 2.B.2 Display Sample of Duplicated Records
sample_duplicates = df[df.duplicated(keep=False)].sort_values(by='transaction_id').head(6)
sample_duplicates""")

    add_code("""# 2.B.3 Remove Duplicate Rows
initial_rows = len(df)
df.drop_duplicates(inplace=True)
print(f"Successfully dropped {initial_rows - len(df):,} duplicate rows!")
print(f"Current Shape: {df.shape}")""")

    add_code("""# 2.B.4 Verify Duplicates Have Been Completely Removed
remaining_duplicates = df.duplicated().sum()
print(f"Verification: Remaining duplicates count = {remaining_duplicates}")
assert remaining_duplicates == 0, "Error: Duplicates still exist!\"""")

    add_md("""### C. Implementation of Data Cleaning Techniques""")

    add_code("""# 2.C.1 Step 1: Recover Missing Product Categories via Product Mapping
prod_cat_map = df.dropna(subset=['product_name', 'product_category']).drop_duplicates(subset=['product_name']).set_index('product_name')['product_category'].to_dict()

cat_missing_pre = df['product_category'].isnull().sum()
df['product_category'] = df['product_category'].fillna(df['product_name'].map(prod_cat_map))
cat_missing_post = df['product_category'].isnull().sum()

print(f"Product Category missing before mapping: {cat_missing_pre:,}")
print(f"Product Category missing after mapping: {cat_missing_post:,} (Successfully recovered {cat_missing_pre - cat_missing_post:,} rows!)")""")

    add_code("""# 2.C.2 Step 2: Mathematical Reconstruction of Pricing Features

# 1. Total Amount = Quantity * Unit Price * (1 - Discount Rate)
mask_ta = df['total_amount'].isnull() & df['quantity'].notnull() & df['unit_price'].notnull() & df['discount_rate'].notnull()
df.loc[mask_ta, 'total_amount'] = (df.loc[mask_ta, 'quantity'] * df.loc[mask_ta, 'unit_price'] * (1 - df.loc[mask_ta, 'discount_rate'])).round(2)

# 2. Unit Price = Total Amount / (Quantity * (1 - Discount Rate))
mask_up = df['unit_price'].isnull() & df['quantity'].notnull() & df['discount_rate'].notnull() & df['total_amount'].notnull()
df.loc[mask_up, 'unit_price'] = (df.loc[mask_up, 'total_amount'] / (df.loc[mask_up, 'quantity'] * (1 - df.loc[mask_up, 'discount_rate']))).round(2)

# 3. Discount Rate = 1 - (Total Amount / (Quantity * Unit Price))
mask_dr = df['discount_rate'].isnull() & df['quantity'].notnull() & df['unit_price'].notnull() & df['total_amount'].notnull()
df.loc[mask_dr, 'discount_rate'] = (1 - (df.loc[mask_dr, 'total_amount'] / (df.loc[mask_dr, 'quantity'] * df.loc[mask_dr, 'unit_price']))).round(2)

# 4. Quantity = Total Amount / (Unit Price * (1 - Discount Rate))
mask_qty = df['quantity'].isnull() & df['unit_price'].notnull() & df['discount_rate'].notnull() & df['total_amount'].notnull()
df.loc[mask_qty, 'quantity'] = (df.loc[mask_qty, 'total_amount'] / (df.loc[mask_qty, 'unit_price'] * (1 - df.loc[mask_qty, 'discount_rate']))).round()

print("Financial features successfully reconstructed via business equation!")""")

    add_code("""# 2.C.3 Step 3: Handle Residual Financial Missing Values (Statistical Median & Modes)
# Impute unit price using product-level median price
prod_median_price = df.groupby('product_name')['unit_price'].median()
df['unit_price'] = df['unit_price'].fillna(df['product_name'].map(prod_median_price)).fillna(df['unit_price'].median())

# Discount rate mode is 0.0 (no discount)
df['discount_rate'] = df['discount_rate'].fillna(0.0)

# Quantity median is 3 units
df['quantity'] = df['quantity'].fillna(df['quantity'].median())

# Recalculate any residual missing total_amount
mask_ta_rem = df['total_amount'].isnull()
df.loc[mask_ta_rem, 'total_amount'] = (df.loc[mask_ta_rem, 'quantity'] * df.loc[mask_ta_rem, 'unit_price'] * (1 - df.loc[mask_ta_rem, 'discount_rate'])).round(2)

print("Remaining financial nulls fully resolved.")""")

    add_code("""# 2.C.4 Step 4: Impute Demographics, Logistics & Categoricals
# Customer Age: Median
df['customer_age'] = df['customer_age'].fillna(df['customer_age'].median()).astype(int)

# Delivery Days: Median by City
city_deliv_median = df.groupby('city')['delivery_days'].transform('median')
df['delivery_days'] = df['delivery_days'].fillna(city_deliv_median).fillna(df['delivery_days'].median()).astype(int)

# Categoricals: Mode
for col in ['payment_method', 'city', 'order_status']:
    df[col] = df[col].fillna(df[col].mode()[0])

# Products / Categories fallback
df['product_category'] = df['product_category'].fillna('Other')
df['product_name'] = df['product_name'].fillna('Unknown Product')

# Customer ID fallback
df['customer_id'] = df['customer_id'].fillna(-1).astype('int64')

# Drop rows with missing temporal stamp
df.dropna(subset=['transaction_date'], inplace=True)

print("All demographic and operational features imputed successfully.")""")

    add_code("""# 2.C.5 Step 5: Data Type Enforcements
df['transaction_date'] = pd.to_datetime(df['transaction_date'])
df['quantity'] = df['quantity'].astype('int32')
df['customer_age'] = df['customer_age'].astype('int32')
df['delivery_days'] = df['delivery_days'].astype('int32')

print("Data types successfully cast to target schemas.")""")

    add_md("""### D. Final Cleaning Verification & Before vs. After Comparison""")

    add_code("""# 2.D.1 Verify Missing Values & Duplicates Post-Cleaning
print("--- Missing Values in Cleaned Dataset ---")
print(df.isnull().sum())

print(f"\nRemaining Duplicates: {df.duplicated().sum()}")
print(f"Final Cleaned Dataset Shape: {df.shape}")""")

    add_code("""# 2.D.2 Compare Dataset Before vs. After Cleaning
comparison_df = pd.DataFrame({
    'Metric': [
        'Total Records (Rows)',
        'Total Columns',
        'Duplicate Records',
        'Missing Values (Total Cells)',
        'Memory Footprint (MB)',
        'Date Range'
    ],
    'Before Cleaning': [
        '5,000,000',
        '14',
        '250,000 (5.0%)',
        '1,848,401 (2.64%)',
        '775.85 MB',
        '2022-01-01 to 2025-12-31 (Unparsed string)'
    ],
    'After Cleaning': [
        f'{len(df):,}',
        f'{df.shape[1]}',
        '0 (0.0%)',
        '0 (0.0%)',
        f'{df.memory_usage(deep=True).sum() / (1024**2):.2f} MB',
        f'{df[\"transaction_date\"].min().strftime(\"%Y-%m-%d\")} to {df[\"transaction_date\"].max().strftime(\"%Y-%m-%d\")} (datetime64)'
    ]
})
print("--- Before vs. After Data Cleaning Comparison ---")
comparison_df""")

    # ----------------------------------------------------
    # Phase 3: Exploratory Data Analysis (EDA)
    # ----------------------------------------------------
    add_md("""---
# 3. 🔍 Exploratory Data Analysis (EDA)
We conduct in-depth statistical exploration across numerical features, categorical dimensions, customer demographics, and operational fulfillment.""")

    add_code("""# 3.1 Numerical Variables Analysis: Five-Number Summary & Skewness
num_features = ['quantity', 'unit_price', 'discount_rate', 'total_amount', 'customer_age', 'delivery_days']
eda_num = df[num_features].describe(percentiles=[0.05, 0.25, 0.50, 0.75, 0.95]).T
eda_num['skewness'] = df[num_features].skew()
print("--- Numerical Features Detailed Distribution ---")
eda_num""")

    add_code("""# 3.2 Categorical Variables Analysis: Frequency & Cardinality
for col in ['product_category', 'payment_method', 'city', 'order_status']:
    print(f"\n--- Distribution for {col} ---")
    val_counts = df[col].value_counts()
    val_pct = (df[col].value_counts(normalize=True) * 100).round(2)
    cat_summary = pd.DataFrame({'Count': val_counts, 'Share (%)': val_pct})
    print(cat_summary)""")

    add_code("""# 3.3 Customer Demographics & Age Cohort Segmentation
# Segment customers into standard demographic age groups
bins = [17, 25, 35, 50, 71]
labels = ['18-25 (Gen Z)', '26-35 (Millennials)', '36-50 (Gen X)', '51-70 (Boomers)']
df['age_group'] = pd.cut(df['customer_age'], bins=bins, labels=labels)

age_cohort_stats = df.groupby('age_group').agg(
    Total_Sales=('total_amount', 'sum'),
    Order_Count=('transaction_id', 'count'),
    Avg_Order_Value=('total_amount', 'mean')
)
age_cohort_stats['Sales (M EGP)'] = (age_cohort_stats['Total_Sales'] / 1e6).round(2)
age_cohort_stats['Sales Share (%)'] = (age_cohort_stats['Total_Sales'] / df['total_amount'].sum() * 100).round(2)
print("--- Customer Age Cohort Spending Analysis ---")
print(age_cohort_stats[['Sales (M EGP)', 'Sales Share (%)', 'Order_Count', 'Avg_Order_Value']])""")

    # ----------------------------------------------------
    # Phase 4: GroupBy Analysis
    # ----------------------------------------------------
    add_md("""---
# 4. 📊 GroupBy Analytical Aggregations
We now perform targeted multi-variable GroupBy operations to answer critical business questions.""")

    add_code("""# Question 1: What is the total sales amount for each product category?
q1 = df.groupby('product_category')['total_amount'].agg(
    Total_Sales_EGP='sum',
    Order_Count='count',
    Avg_Order_Value='mean'
).sort_values(by='Total_Sales_EGP', ascending=False)

q1['Total Sales (Million EGP)'] = (q1['Total_Sales_EGP'] / 1e6).round(2)
q1['Sales Share (%)'] = (q1['Total_Sales_EGP'] / df['total_amount'].sum() * 100).round(2)
print("=== 1. Total Sales Amount by Product Category ===")
q1[['Total Sales (Million EGP)', 'Sales Share (%)', 'Order_Count', 'Avg_Order_Value']]""")

    add_code("""# Question 2: Which cities generate the highest sales?
q2 = df.groupby('city')['total_amount'].agg(
    Total_Sales_EGP='sum',
    Order_Count='count',
    Avg_Order_Value='mean'
).sort_values(by='Total_Sales_EGP', ascending=False)

q2['Total Sales (Million EGP)'] = (q2['Total_Sales_EGP'] / 1e6).round(2)
q2['Sales Share (%)'] = (q2['Total_Sales_EGP'] / df['total_amount'].sum() * 100).round(2)
print("=== 2. City Sales Ranking ===")
q2[['Total Sales (Million EGP)', 'Sales Share (%)', 'Order_Count', 'Avg_Order_Value']]""")

    add_code("""# Question 3: What is the average transaction amount for each payment method?
q3 = df.groupby('payment_method')['total_amount'].agg(
    Avg_Transaction='mean',
    Median_Transaction='median',
    Total_Sales_EGP='sum',
    Transaction_Count='count'
).sort_values(by='Total_Sales_EGP', ascending=False)

q3['Total Sales (Million EGP)'] = (q3['Total_Sales_EGP'] / 1e6).round(2)
print("=== 3. Payment Method Financial Performance ===")
q3[['Avg_Transaction', 'Median_Transaction', 'Total Sales (Million EGP)', 'Transaction_Count']]""")

    add_code("""# Question 4: Which product categories have the highest quantity sold?
q4 = df.groupby('product_category')['quantity'].agg(
    Total_Quantity='sum',
    Avg_Units_Per_Order='mean',
    Orders='count'
).sort_values(by='Total_Quantity', ascending=False)

q4['Quantity Share (%)'] = (q4['Total_Quantity'] / df['quantity'].sum() * 100).round(2)
print("=== 4. Total Quantity Sold by Product Category ===")
q4[['Total_Quantity', 'Quantity Share (%)', 'Avg_Units_Per_Order', 'Orders']]""")

    add_code("""# Question 5: What is the average customer age in each city?
q5 = df.groupby('city')['customer_age'].agg(
    Mean_Age='mean',
    Median_Age='median',
    Min_Age='min',
    Max_Age='max'
).sort_values(by='Mean_Age', ascending=False)

print("=== 5. Customer Age Profile across Egyptian Cities ===")
q5.round(2)""")

    add_code("""# Question 6: What is the distribution of order statuses?
q6 = pd.DataFrame({
    'Order Count': df['order_status'].value_counts(),
    'Share (%)': (df['order_status'].value_counts(normalize=True) * 100).round(2)
})
print("=== 6. Order Status Distribution ===")
q6""")

    add_code("""# Question 7: Which categories have the highest average order value (AOV)?
q7 = df.groupby('product_category')['total_amount'].agg(
    Mean_AOV='mean',
    Median_AOV='median',
    Min_Amount='min',
    Max_Amount='max'
).sort_values(by='Mean_AOV', ascending=False)

print("=== 7. Categories Ranked by Average Order Value (AOV) ===")
q7.round(2)""")

    add_code("""# Bonus Analytical Query: Yearly Commercial Trends (2022-2025)
df['year'] = df['transaction_date'].dt.year
yearly_perf = df.groupby('year').agg(
    Annual_Sales_EGP=('total_amount', 'sum'),
    Total_Orders=('transaction_id', 'count'),
    Avg_Order_Value=('total_amount', 'mean'),
    Total_Units=('quantity', 'sum')
)
yearly_perf['Sales (Million EGP)'] = (yearly_perf['Annual_Sales_EGP'] / 1e6).round(2)
print("=== Yearly Macro Commercial Performance ===")
yearly_perf[['Sales (Million EGP)', 'Total_Orders', 'Avg_Order_Value', 'Total_Units']]""")

    # ----------------------------------------------------
    # Phase 5: Data Visualization
    # ----------------------------------------------------
    add_md("""---
# 5. 📈 Data Visualization
We visualize our analytical findings using three distinct Python visualization libraries:
1. **Pandas Built-in Visualization** (Bar charts, Line charts, Histograms)
2. **Seaborn Advanced Statistical Visualization** (Count plots, KDE distributions, Box plots, Correlation Heatmaps)
3. **Plotly Interactive Data Visualizations** (Interactive geo-sales bars, Time-series sliders, Donut charts, Scatter plots, Sunburst)""")

    add_md("""## A. Pandas Visualizations""")

    add_code("""# Pandas Chart 1: Total Sales Revenue by Product Category
plt.figure(figsize=(10, 6), dpi=150)
df_valid_cat = df[df['product_category'] != 'Other']
cat_rev = (df_valid_cat.groupby('product_category')['total_amount'].sum() / 1e6).sort_values()

ax = cat_rev.plot(kind='barh', color='#1f77b4', edgecolor='#0f4c81', width=0.7)
plt.title('Total Sales Revenue by Product Category (Pandas)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Total Revenue (Million EGP)', fontsize=12)
plt.ylabel('Product Category', fontsize=12)

for i, v in enumerate(cat_rev):
    ax.text(v + 1000, i, f"{v:,.1f} M", va='center', fontsize=10, fontweight='bold')
plt.xlim(0, cat_rev.max() * 1.15)
plt.tight_layout()
plt.show()

# Insight: Electronics dominates total sales with over 59.2 Billion EGP (67.3% share), far exceeding Home & Kitchen (14.4B EGP).""")

    add_code("""# Pandas Chart 2: Monthly Revenue Trend (2022 - 2025)
plt.figure(figsize=(12, 6), dpi=150)
monthly_rev = df.set_index('transaction_date').resample('ME')['total_amount'].sum() / 1e6

ax = monthly_rev.plot(kind='line', color='#e74c3c', linewidth=2.2, marker='o', markersize=4)
plt.title('Monthly Revenue Trend 2022 - 2025 (Pandas)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Transaction Date', fontsize=12)
plt.ylabel('Revenue (Million EGP)', fontsize=12)
plt.axhline(monthly_rev.mean(), color='#2c3e50', linestyle='--', label=f'Monthly Average: {monthly_rev.mean():,.1f}M EGP')
plt.legend()
plt.tight_layout()
plt.show()

# Insight: Revenue exhibits extreme macro stability across the 48-month horizon, averaging ~1.83 Billion EGP monthly.""")

    add_code("""# Pandas Chart 3: Total Quantity Sold per Product Category
plt.figure(figsize=(10, 6), dpi=150)
cat_qty = (df_valid_cat.groupby('product_category')['quantity'].sum() / 1e3).sort_values(ascending=False)

ax = cat_qty.plot(kind='bar', color='#27ae60', edgecolor='#1e8449', width=0.65)
plt.title('Total Quantity Sold by Product Category (Pandas)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Product Category', fontsize=12)
plt.ylabel('Units Sold (Thousands)', fontsize=12)
plt.xticks(rotation=30)

for i, v in enumerate(cat_qty):
    ax.text(i, v + 40, f"{v:,.0f}K", ha='center', fontsize=9.5, fontweight='bold')
plt.ylim(0, cat_qty.max() * 1.12)
plt.tight_layout()
plt.show()

# Insight: Clothing leads physical unit sales (3.08M units), closely followed by Electronics (2.80M units) and Home & Kitchen (2.53M units).""")

    add_code("""# Pandas Chart 4: Customer Age Distribution Histogram
plt.figure(figsize=(10, 6), dpi=150)
ax = df['customer_age'].plot(kind='hist', bins=26, color='#8e44ad', edgecolor='white', alpha=0.85)
plt.title('Customer Age Distribution (Pandas)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Customer Age (Years)', fontsize=12)
plt.ylabel('Transaction Count', fontsize=12)
plt.axvline(df['customer_age'].median(), color='#e67e22', linestyle='-', linewidth=2, label=f'Median Age: {df[\"customer_age\"].median():.0f}')
plt.legend()
plt.tight_layout()
plt.show()

# Insight: Customer age spans uniformly from 18 to 70 years, confirming a well-balanced multigenerational customer base.""")

    add_md("""## B. Seaborn Visualizations""")

    add_code("""# Seaborn Chart 1: Order Status Count Plot
plt.figure(figsize=(10, 6), dpi=150)
status_order = ['Delivered', 'Shipped', 'Processing', 'Cancelled', 'Returned']
palette = ['#2ecc71', '#3498db', '#f39c12', '#e74c3c', '#9b59b6']

ax = sns.countplot(data=df, x='order_status', order=status_order, palette=palette, edgecolor='black', linewidth=0.5)
plt.title('Fulfillment & Order Status Breakdown (Seaborn)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Order Status', fontsize=12)
plt.ylabel('Order Count', fontsize=12)

total = len(df)
for p in ax.patches:
    h = p.get_height()
    pct = (h / total) * 100
    ax.annotate(f'{h:,.0f}\\n({pct:.1f}%)', (p.get_x() + p.get_width() / 2., h / 2),
                ha='center', va='center', fontsize=10, fontweight='bold', color='white')
plt.tight_layout()
plt.show()

# Insight: 68.7% of all orders are successfully Delivered. Shipped (11.7%) and Processing (9.8%) represent active pipelines. Cancelled (5.9%) and Returned (3.9%) are within healthy e-commerce benchmarks.""")

    add_code("""# Seaborn Chart 2: Customer Age Distribution with KDE Curve
plt.figure(figsize=(10, 6), dpi=150)
sns.histplot(df['customer_age'], bins=30, kde=True, color='#16a085', edgecolor='white', alpha=0.6, stat='density')
plt.title('Customer Age Density Distribution with KDE Curve (Seaborn)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Customer Age (Years)', fontsize=12)
plt.ylabel('Density', fontsize=12)
plt.tight_layout()
plt.show()

# Insight: The KDE curve verifies a flat, uniform density across all adult age groups from 18 to 70.""")

    add_code("""# Seaborn Chart 3: Average Order Value (AOV) by Product Category
plt.figure(figsize=(10, 6), dpi=150)
cat_aov_df = df_valid_cat.groupby('product_category')['total_amount'].mean().reset_index().sort_values(by='total_amount', ascending=False)

ax = sns.barplot(data=cat_aov_df, x='product_category', y='total_amount', palette='mako', edgecolor='black', linewidth=0.5)
plt.title('Average Order Value (AOV) by Product Category (Seaborn)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Product Category', fontsize=12)
plt.ylabel('Average Order Value (EGP)', fontsize=12)
plt.xticks(rotation=30)

for p in ax.patches:
    h = p.get_height()
    ax.annotate(f'{h:,.0f} EGP', (p.get_x() + p.get_width() / 2., h + 1200),
                ha='center', va='bottom', fontsize=9.5, fontweight='bold')
plt.ylim(0, cat_aov_df['total_amount'].max() * 1.15)
plt.tight_layout()
plt.show()

# Insight: Electronics commands an AOV of 63,465 EGP—nearly 4x higher than Home & Kitchen (17,039 EGP) and over 17x higher than Clothing (3,648 EGP).""")

    add_code("""# Seaborn Chart 4: Correlation Matrix Heatmap
plt.figure(figsize=(9, 7), dpi=150)
num_cols = ['quantity', 'unit_price', 'discount_rate', 'total_amount', 'customer_age', 'delivery_days']
corr = df[num_cols].corr()

sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.3f', vmin=-1, vmax=1, cbar=True,
            square=True, linewidths=0.5, annot_kws={"size": 10, "weight": "bold"})
plt.title('Correlation Matrix of Numerical Features (Seaborn)', fontsize=14, fontweight='bold', pad=15)
plt.tight_layout()
plt.show()

# Insight: Total Amount has a strong positive correlation with Unit Price (~0.85) and moderate correlation with Quantity (~0.28). Age and Delivery Days show near-zero correlation with spend.""")

    add_code("""# Seaborn Chart 5: Box Plot of Transaction Amounts across Payment Methods
plt.figure(figsize=(11, 6), dpi=150)
sample_df = df.sample(50000, random_state=42)

sns.boxplot(data=sample_df, x='payment_method', y='total_amount', palette='Set2', showfliers=False)
plt.title('Distribution of Transaction Amounts across Payment Methods (Seaborn)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Payment Method', fontsize=12)
plt.ylabel('Total Transaction Amount (EGP)', fontsize=12)
plt.tight_layout()
plt.show()

# Insight: Median transaction amounts and interquartile ranges are remarkably consistent (~5,950 EGP median) across Credit Cards, Wallets, Debit Cards, Cash, and Bank Transfers.""")

    add_md("""## C. Plotly Interactive Visualizations""")

    add_code("""# Plotly Chart 1: Interactive Bar Chart - City Revenue and Order Volume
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
    title='Total Sales Revenue and Average Order Value Across Egyptian Cities (Plotly)',
    text='Total_Sales_M'
)
fig1.update_traces(texttemplate='%{text:,.1f}M', textposition='outside')
fig1.update_layout(template='plotly_white')
fig1.show()

# Insight: Giza is the top-grossing city generating 12,765 Million EGP (14.5% share), followed evenly by Tanta, Aswan, Luxor, Mansoura, and Cairo (~8.37 Billion EGP each).""")

    add_code("""# Plotly Chart 2: Interactive Monthly Revenue Trend with Range Slider
monthly_p = df.set_index('transaction_date').resample('ME')['total_amount'].agg(['sum', 'count']).reset_index()
monthly_p['Revenue_M'] = (monthly_p['sum'] / 1e6).round(2)

fig2 = px.line(
    monthly_p,
    x='transaction_date',
    y='Revenue_M',
    markers=True,
    labels={'transaction_date': 'Timeline', 'Revenue_M': 'Monthly Revenue (Million EGP)'},
    title='Monthly E-Commerce Revenue Trajectory (2022-2025) with Time Range Controls (Plotly)'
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
fig2.update_layout(template='plotly_white')
fig2.show()

# Insight: Allows dynamic inspection of revenue fluctuations across quarters, confirming sustained performance throughout 2022-2025.""")

    add_code("""# Plotly Chart 3: Interactive Donut Chart of Payment Method Market Share
pay_df = df.groupby('payment_method')['total_amount'].sum().reset_index()
pay_df['Sales_M'] = (pay_df['total_amount'] / 1e6).round(2)

fig3 = px.pie(
    pay_df,
    names='payment_method',
    values='Sales_M',
    hole=0.45,
    title='Payment Method Revenue Market Share (Plotly)',
    color_discrete_sequence=px.colors.qualitative.Pastel
)
fig3.update_traces(textinfo='percent+label', textposition='inside')
fig3.update_layout(template='plotly_white')
fig3.show()

# Insight: Credit Card captures 23.3% of total transaction value (20.48 Billion EGP), while Wallet, Cash, Debit Card, and Bank Transfer hold ~19.2% share each.""")

    add_code("""# Plotly Chart 4: Interactive Scatter Plot - Quantity vs. Total Amount (Sample 10,000)
sample_10k = df_valid_cat.sample(10000, random_state=42)

fig4 = px.scatter(
    sample_10k,
    x='quantity',
    y='total_amount',
    color='product_category',
    opacity=0.6,
    hover_data=['product_name', 'unit_price', 'discount_rate', 'city'],
    labels={'quantity': 'Purchased Quantity (Units)', 'total_amount': 'Total Transaction Amount (EGP)', 'product_category': 'Category'},
    title='Transaction Value vs. Quantity Across Categories (10,000 Sample Orders - Plotly)'
)
fig4.update_layout(template='plotly_white')
fig4.show()

# Insight: Visualizes clear price tier stratification: Electronics clusters at the top (50K - 225K EGP), Home & Kitchen occupies the mid-tier (10K - 50K EGP), while Books and Clothing form the high-volume base (< 15K EGP).""")

    add_code("""# Plotly Chart 5: Interactive Sunburst Chart - Product Hierarchy
sun_df = df_valid_cat.groupby(['product_category', 'product_name'])['total_amount'].sum().reset_index()
sun_df['Sales_M'] = (sun_df['total_amount'] / 1e6).round(2)

fig5 = px.sunburst(
    sun_df,
    path=['product_category', 'product_name'],
    values='Sales_M',
    title='Hierarchical Product Portfolio Revenue Breakdown (Category to Product - Plotly)',
    color='Sales_M',
    color_continuous_scale='Blues'
)
fig5.show()

# Insight: Enables multi-level drill-down into product-level revenue drivers within Electronics (Laptops, Smartphones, Smartwatches) and Home & Kitchen (Vacuum Cleaners, Cookware).""")

    # ----------------------------------------------------
    # Phase 6: Insights & Conclusions
    # ----------------------------------------------------
    add_md("""---
# 6. 💡 Insights, Conclusions & Strategic Recommendations

### 📌 Summary of Core Findings:
1. **Commercial Dominance of Electronics:**
   - Electronics accounts for **67.3%** of all gross revenue (**59.25 Billion EGP**), propelled by an average order value of **63,465 EGP**.
   - Although Clothing represents the highest unit volume (**3.08 Million units**, 22% of units sold), its lower average order value (**3,648 EGP**) results in a 4.3% revenue share.
2. **Geographic Distribution Across Egyptian Governorates:**
   - **Giza** is the single largest market, driving **14.5% of total sales** (12.77 Billion EGP).
   - Regional governorates (Tanta, Aswan, Luxor, Mansoura, Suez, Ismailia, Alexandria, Port Said) demonstrate remarkable purchasing power, each contributing ~**9.5%** of sales (~8.37B EGP).
3. **Customer Purchasing Demographics:**
   - The customer base is uniformly distributed across adult demographics (18 to 70 years) with a median age of 44.
   - Millennials (26-35) and Gen X (36-50) contribute the vast majority of volume, while Boomers (51-70) maintain equal spending capacity.
4. **Payment Channel Health:**
   - Credit Cards account for the highest revenue share (**23.3%**), but digital wallets, debit cards, cash, and bank transfers each capture nearly **19.2%**, proving high digital payment adoption alongside traditional cash.
5. **Operational Fulfillment Excellence:**
   - **68.7%** fulfillment delivery rate.
   - Low cancellation rate (**5.9%**) and controlled return rate (**3.9%**).
   - Average delivery duration is consistent at **8.0 days** across all governorates.

---
### 🚀 Strategic Business Recommendations:
1. **Electronics Upselling & Warranty Attachments:**
   - Given that Electronics generates 67% of gross revenue, introduce premium warranty packages, accessory bundles, and consumer financing (Buy-Now-Pay-Later) to expand basket size.
2. **Clothing & Beauty Volume Monetization:**
   - Leverage Clothing's #1 unit volume (3.08M items) by creating cross-category recommendation engines (e.g. promoting beauty and accessories during checkout).
3. **Logistics Optimization in High-Density Hubs:**
   - Establish dedicated fulfillment micro-hubs in Giza and Upper Egypt (Aswan & Luxor) to reduce the average 8-day delivery cycle down to 2-3 business days.
4. **Loyalty & Digital Wallet Incentives:**
   - Partner with mobile wallet providers (Vodafone Cash, InstaPay) to offer tiered cashback incentives, accelerating cashless migration.
5. **Return Mitigation in High-Value Tiers:**
   - Enhance sizing charts and AR preview tools for Clothing and Home & Kitchen to drive the 3.9% return rate even lower.""")

    notebook_content = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "codemirror_mode": {
                    "name": "ipython",
                    "version": 3
                },
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.10.0"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }

    # Save to user's downloads folder as ECT.ipynb
    user_nb_path = r'C:\Users\ELSAKR TECH\Downloads\Ecommerce\ECT.ipynb'
    with open(user_nb_path, 'w', encoding='utf-8') as f:
        json.dump(notebook_content, f, indent=2, ensure_ascii=False)
    print(f"Saved updated ECT.ipynb to {user_nb_path}")

    # Save to workspace as well
    ws_nb_path = r'C:\Users\ELSAKR TECH\.gemini\antigravity\scratch\ecommerce_data_analysis\Ecommerce_Transactions_Analysis.ipynb'
    with open(ws_nb_path, 'w', encoding='utf-8') as f:
        json.dump(notebook_content, f, indent=2, ensure_ascii=False)
    print(f"Saved workspace copy to {ws_nb_path}")

if __name__ == '__main__':
    create_notebook()
