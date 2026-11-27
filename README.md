# 🛒 E-Commerce Transactions Data Analysis & Business Intelligence (5 Million Records)
### End-to-End Data Quality Optimization, Exploratory Data Analysis (EDA), Advanced GroupBy Analytics, and Multi-Library Visualizations (Pandas, Seaborn, Plotly)

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Seaborn](https://img.shields.io/badge/Seaborn-Statistical_Data_Viz-4C72B0?style=for-the-badge)](https://seaborn.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-Interactive_Dashboards-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)
[![PowerPoint Presentation](https://img.shields.io/badge/Presentation-19_Slides_Deck-D24726?style=for-the-badge&logo=microsoftpowerpoint&logoColor=white)](presentation/Ecommerce_Data_Analysis_Presentation.pptx)
[![SQL Server](https://img.shields.io/badge/SQL_Server-Star_Schema-CC292B?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)](sql/)
[![Power BI](https://img.shields.io/badge/Power_BI-DAX_Intelligence-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](powerbi/)

---

## 📌 Executive Summary
An enterprise-grade Data Science and Business Intelligence project analyzing **5,000,000 transactions** spanning 2022 to 2025 across 10 Egyptian governorates and 7 core retail categories, accounting for over **88.05 Billion EGP in gross transaction volume**.

The project resolves critical data quality issues (250,000 exact duplicates, corrupted financial attributes, missing categories) using **domain-specific mathematical equations** and deterministic catalog mapping, followed by in-depth **GroupBy analytical modeling** and **14 high-impact visualizations** across **Pandas**, **Seaborn**, and **Plotly**.

---

## 🏗️ Project Architecture & Pipeline

```mermaid
flowchart TD
    Raw["Raw Dataset (5,000,000 Rows, 14 Columns)"] --> Audit["Data Quality Diagnostics"]
    Audit --> Dedup["Deduplication: Remove 250,000 Exact Duplicates (5%)"]
    Dedup --> CatMap["Catalog Lookup: Recover 46,945 Missing Categories"]
    CatMap --> MathRec["Mathematical Financial Reconstruction: Total = Qty * Price * (1 - Disc)"]
    MathRec --> StatImp["Statistical Imputation: Median Age (44), Median Delivery (8), Modal Categoricals"]
    StatImp --> TypeCast["Type Downcasting: datetime64, int32, categories"]
    TypeCast --> Clean["Cleaned Dataset (4,677,997 Pristine Rows, 0 Nulls, 0 Duplicates)"]
    Clean --> EDA["Exploratory Data Analysis (EDA)"]
    Clean --> GroupBy["GroupBy Business Intelligence (7 Core Queries)"]
    Clean --> Viz["Data Visualization Suite (Pandas, Seaborn, Plotly)"]
    GroupBy --> Insights["Commercial Insights & Strategic Recommendations"]
    Viz --> PPTX["Executive Presentation (19-Slide Widescreen Deck)"]
```

---

## 🧹 Data Cleaning & Quality Optimization

### 1. Mathematical Financial Reconstruction (The Core Innovation)
Rather than applying listwise deletion (which would discard over **1.25 million records / 25%+ of data**) or generic mean substitution, missing financial values were reconstructed using the commercial transaction equation:

$$\text{Total Amount} = \text{Quantity} \times \text{Unit Price} \times (1 - \text{Discount Rate})$$

* **Total Amount Missing:** Reconstructed 116,199 rows with exact cent precision.
* **Unit Price Missing:** Reconstructed 115,778 rows via $\frac{\text{Total}}{\text{Qty} \times (1 - \text{Discount})}$.
* **Discount Rate Missing:** Reconstructed 140,416 rows via $1 - \frac{\text{Total}}{\text{Qty} \times \text{Price}}$.
* **Quantity Missing:** Reconstructed 92,574 rows to discrete integers.
* **Result:** Over **92%** of corrupted financial attributes restored with 100% mathematical precision.

### 2. Catalog Lookup Imputation
Products strictly map 1-to-1 to a single category (e.g. *Laptop* $\rightarrow$ *Electronics*, *Sunscreen* $\rightarrow$ *Beauty*). This deterministic mapping recovered **46,945 missing category labels** with 100% ground-truth accuracy.

### 3. Before vs. After Cleaning Transformation Matrix

| Audit Metric | Raw Dataset | Cleaned Dataset | Impact |
| :--- | :--- | :--- | :--- |
| **Total Rows** | 5,000,000 | **4,677,997** | 250K duplicates & 72K dateless rows removed |
| **Duplicate Rows** | 250,000 (5.00%) | **0 (0.00%)** | Eliminated false revenue inflation (~4.4B EGP) |
| **Missing Cells** | 1,848,401 (2.64%) | **0 (0.00%)** | 100% complete matrix across all 14 columns |
| **Financial Integrity** | 499,719 corrupted cells | **0 corrupted cells** | 92%+ mathematically reconstructed |
| **Category Recovery** | 50,116 missing | **0 missing** | 46,945 exact SKU mapping recoveries |
| **Memory Footprint** | 775.85 MB | **535.34 MB** | **31% memory reduction** via schema downcasting |

---

## 📊 GroupBy Business Intelligence Results

| Analytical Dimension | Top Findings & Metrics | Strategic Business Takeaway |
| :--- | :--- | :--- |
| **1. Category Sales (Q1)** | **Electronics:** 59.25B EGP (67.3%), **Home & Kitchen:** 14.37B EGP (16.3%) | Electronics is the undisputed revenue engine. |
| **2. Geographic Sales (Q2)** | **Giza:** 12.77B EGP (14.5%); other 9 cities: ~8.37B EGP each (~9.5%) | Giza is #1; deep demand in Upper Egypt and Delta. |
| **3. Payment Methods (Q3)** | **Credit Card:** 20.48B EGP (23.3%); Wallets, Cash, Debit: ~16.9B each | Consistent average order value (~18,820 EGP) across channels. |
| **4. Physical Quantities (Q4)** | **Clothing:** 3,086,099 units (22.0%); **Electronics:** 2,801,942 units (20.0%) | Clothing drives top-of-funnel customer acquisition. |
| **5. Customer Age Profile (Q5)** | Mean age is virtually identical across all cities (**~44.0 years**) | Multigenerational customer base across governorates. |
| **6. Fulfillment Status (Q6)** | **Delivered:** 68.67%, **Shipped:** 11.74%, **Cancelled:** 5.88%, **Returned:** 3.92% | Strong fulfillment health (< 10% cancellation + returns). |
| **7. Average Order Value (Q7)** | **Electronics:** 63,465 EGP, **Home & Kitchen:** 17,039 EGP, **Clothing:** 3,648 EGP | High-value ticket items dictate platform gross margins. |

---

## 📈 Visualizations Gallery

### A. Pandas Visualizations
| Category Sales Revenue | Monthly Trajectory 2022-2025 |
| :---: | :---: |
| ![Category Revenue](visualizations/pandas_1_category_revenue.png) | ![Monthly Trend](visualizations/pandas_2_monthly_trend.png) |
| **Total Units Sold by Category** | **Customer Age Distribution** |
| ![Units Sold](visualizations/pandas_3_category_quantity.png) | ![Age Distribution](visualizations/pandas_4_age_histogram.png) |

### B. Seaborn Statistical Visualizations
| Order Status Breakdown | Customer Age KDE Density |
| :---: | :---: |
| ![Order Status](visualizations/seaborn_1_order_status_count.png) | ![Age KDE](visualizations/seaborn_2_age_kde.png) |
| **Average Order Value by Category** | **Correlation Matrix Heatmap** |
| ![AOV Barplot](visualizations/seaborn_3_category_aov_barplot.png) | ![Correlation Heatmap](visualizations/seaborn_4_correlation_heatmap.png) |

### C. Plotly Interactive Dashboards (HTML & Static Previews)
| Interactive City Sales & AOV | Time-Series Range Slider |
| :---: | :---: |
| [![City Sales](visualizations/plotly_1_city_sales.png)](interactive_dashboards/plotly_1_city_sales.html) | [![Time Slider](visualizations/plotly_2_monthly_trend_slider.png)](interactive_dashboards/plotly_2_monthly_trend_slider.html) |
| **Payment Method Market Share** | **Hierarchical Product Sunburst** |
| [![Payment Share](visualizations/plotly_3_payment_pie.png)](interactive_dashboards/plotly_3_payment_pie.html) | [![Sunburst](visualizations/plotly_5_category_sunburst.png)](interactive_dashboards/plotly_5_category_sunburst.html) |

---

## 📂 Repository Directory Layout

```
├── notebooks/
│   ├── ECT.ipynb                                  # Primary assignment Jupyter notebook
│   └── Ecommerce_Transactions_Analysis.ipynb      # Complete analysis notebook
├── presentation/
│   └── Ecommerce_Data_Analysis_Presentation.pptx  # 19-slide executive widescreen deck
├── visualizations/                                # 14 High-resolution (300 DPI) chart images
│   ├── pandas_1_category_revenue.png
│   ├── pandas_2_monthly_trend.png
│   ├── pandas_3_category_quantity.png
│   ├── pandas_4_age_histogram.png
│   ├── seaborn_1_order_status_count.png
│   ├── seaborn_2_age_kde.png
│   ├── seaborn_3_category_aov_barplot.png
│   ├── seaborn_4_correlation_heatmap.png
│   ├── seaborn_5_payment_distribution_boxplot.png
│   ├── plotly_1_city_sales.png
│   ├── plotly_2_monthly_trend_slider.png
│   ├── plotly_3_payment_pie.png
│   ├── plotly_4_quantity_vs_total_scatter.png
│   └── plotly_5_category_sunburst.png
├── interactive_dashboards/                        # Standalone interactive Plotly HTML dashboards
│   ├── plotly_1_city_sales.html
│   ├── plotly_2_monthly_trend_slider.html
│   ├── plotly_3_payment_pie.html
│   ├── plotly_4_quantity_vs_total_scatter.html
│   └── plotly_5_category_sunburst.html
├── scripts/                                       # Modular Python pipelines
│   ├── generate_visualizations.py                 # Generates all 14 charts
│   ├── run_groupby_analysis.py                    # Executes 7 GroupBy operations
│   ├── build_presentation.py                      # Programmatic PPTX presentation builder
│   ├── inspect_data.py                            # Data audit & missingness diagnostics
│   └── test_cleaning.py                           # Cleansing pipeline verification
├── sql/                                           # Star Schema DDL & Analytical SQL Queries
├── powerbi/                                       # DAX Business Measures
└── docs/                                          # Business & Technical Reports
```

---

## 🚀 How to Run & Replicate

1. **Clone the repository:**
   ```bash
   git clone https://github.com/naserashraf-alt/ecommerce-data-analysis.git
   cd ecommerce-data-analysis
   ```

2. **Install dependencies:**
   ```bash
   pip install pandas numpy matplotlib seaborn plotly python-pptx kaleido
   ```

3. **Run the Jupyter Notebook:**
   ```bash
   jupyter notebook notebooks/ECT.ipynb
   ```

4. **Re-generate Visualizations & Presentations:**
   ```bash
   python scripts/generate_visualizations.py
   python scripts/build_presentation.py
   ```

---

## 👨‍💻 Author & Contact
* **Author:** Naser Ashraf
* **GitHub:** [@naserashraf-alt](https://github.com/naserashraf-alt)
* **Email:** naserashraf248@gmail.com
