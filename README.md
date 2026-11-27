# 🛒 E-Commerce Transactions Data Analysis & Business Intelligence (5M Records)

This project performs end-to-end exploratory data analysis (EDA), data quality cleaning, GroupBy aggregations, and multi-library visualizations on a large-scale e-commerce transaction dataset of **5,000,000 transactions (2022 - 2025)** across 10 Egyptian governorates.

---

## 📂 Project Deliverables
* **Jupyter Notebook:** [`ECT.ipynb`](ECT.ipynb) - Contains complete Python code, data exploration, cleaning pipeline, GroupBy analysis, and visualizations (Pandas, Seaborn, Plotly).
* **PowerPoint Presentation:** [`Ecommerce_Data_Analysis_Presentation.pptx`](Ecommerce_Data_Analysis_Presentation.pptx) - Professional 19-slide widescreen (16:9) presentation summarizing the project, methodology, before-vs-after comparison, insights, and recommendations.

---

## 🔍 Key Project Highlights

### 1. Data Cleaning & Preprocessing
* **Duplicate Removal:** Identified and eliminated **250,000 exact duplicate records (5.0%)**, preventing ~4.4 Billion EGP in false revenue inflation.
* **Mathematical Financial Reconstruction:** Reconstructed over **92%** of missing financial attributes (`total_amount`, `unit_price`, `quantity`, `discount_rate`) using the fundamental business formula:
  $$\text{Total Amount} = \text{Quantity} \times \text{Unit Price} \times (1 - \text{Discount Rate})$$
* **Catalog Lookup Imputation:** Explored the 1-to-1 deterministic relationship between product names and categories, recovering **46,945 missing category labels** with 100% accuracy.
* **Demographic & Operational Imputation:** Replaced missing ages with the median age (44 years) and delivery days with city medians (8 days); mode imputation for categorical columns.
* **Final Verified Shape:** **4,677,997 pristine records** with **0 missing values** and **0 duplicates**.

---

### 2. GroupBy & Commercial Insights
* **Product Category Dominance:** **Electronics** is the leading revenue driver with **59.25 Billion EGP (67.3% share)**, followed by **Home & Kitchen** at **14.37 Billion EGP (16.3%)**.
* **Volume vs. Value Paradox:** **Clothing** captured the highest physical volume (**3.08 Million units / 22%**), serving as the primary customer acquisition channel despite lower unit prices.
* **Geographic Distribution:** **Giza** leads all Egyptian cities with **12.77 Billion EGP (14.5%)**, while regional governorates (Tanta, Aswan, Luxor, Mansoura, Cairo, Alexandria, Suez, Ismailia, Port Said) demonstrate balanced purchasing power at ~**8.37 Billion EGP each**.
* **Payment Methods:** Balanced adoption across **Credit Cards (23.3%)**, **Digital Wallets (19.2%)**, **Debit Cards (19.2%)**, **Cash (19.2%)**, and **Bank Transfers (19.2%)** with a steady average transaction amount of ~**18,820 EGP**.
* **Operational Health:** **68.7% Delivered fulfillment rate**, low cancellation rate (**5.9%**), and low return rate (**3.9%**).

---

### 3. Visualizations
The analysis includes comprehensive visualizations across three Python libraries:
* **Pandas:** Bar charts (Category Revenue, Quantity Sold), Monthly Trend Line Chart (2022-2025), and Age Histogram.
* **Seaborn:** Fulfillment Countplot, Customer Age KDE Density Distribution, Category AOV Barplot, Correlation Heatmap, and Payment Boxplots.
* **Plotly:** Interactive City Sales Bar Chart, Time-Series Monthly Revenue with Range Slider, Payment Method Donut Chart, Quantity vs. Total Amount Scatter Plot, and Multi-level Category-to-Product Sunburst Chart.

---

## 🛠️ Requirements & Tech Stack
* **Python 3.10+**
* **Libraries:** `pandas`, `numpy`, `matplotlib`, `seaborn`, `plotly`

---

## 👨‍💻 Author
* **Naser Ashraf** ([@naserashraf-alt](https://github.com/naserashraf-alt))
