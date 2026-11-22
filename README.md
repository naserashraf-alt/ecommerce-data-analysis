# 🛒 E-Commerce End-to-End Sales & Business Intelligence Analytics

![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Microsoft SQL Server](https://img.shields.io/badge/Microsoft%20SQL%20Server-CC292B?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Data Modeling](https://img.shields.io/badge/Data_Modeling-Star_Schema-blue?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

## 📌 Executive Summary
An end-to-end data analytics project transforming raw relational e-commerce transaction data into an enterprise-grade **Star Schema Data Warehouse**, performing deep exploratory and strategic SQL analysis, and developing an interactive **Power BI Executive Dashboard** to drive operational and financial decisions.

---

## 🏗️ Project Architecture & Pipeline

```mermaid
flowchart LR
    A[Raw Relational OLTP Tables] --> B[Data Transformation & Modeling in SQL Server]
    B --> C[(Star Schema Data Warehouse)]
    C --> D[Advanced SQL Analytical Queries]
    C --> E[Power BI Model & DAX Layer]
    E --> F[Executive Interactive Dashboard]
```

### 1. Data Modeling (Star Schema Design)
The original OLTP system (300,000+ transaction records) was re-architected into a standardized dimensional model:
* **Dimension Tables (Context & Attributes):**
  * `Dim_Customers`: Customer demographics, geolocation, and age segmentation.
  * `Dim_Products`: Product catalog, hierarchy (Category/SubCategory), branding, unit cost, and price.
  * `Dim_Promotions`: Marketing campaigns, discount types, and active promotion periods.
  * `Dim_Date`: Dedicated enterprise calendar dimension covering complete date intelligence attributes.
* **Fact Tables (Transactions & Measures):**
  * `Fact_Sales`: Unified line-item transaction grain with pre-calculated gross sales, total cost, and net profit with auto-generated surrogate keys (`SalesKey`).
  * `Fact_Returns`: Post-purchase refunds, return reasons, and quantities.
  * `Fact_Payments`: Cash collection events, channels, and transaction statuses.

---

## 🔍 SQL Strategic Analysis Highlights
The SQL analytics suite covers 10 critical business questions using advanced SQL techniques:
* **Multi-table `JOIN`s:** Combining transactional facts with product and customer dimensions.
* **Aggregations & Filtering:** `SUM`, `AVG`, `COUNT(DISTINCT)` with `GROUP BY` and `HAVING` filters.
* **Customer Segmentation:** Dynamic customer tier classification (`VIP`, `Gold`, `Silver`, `Bronze`) using `CASE WHEN`.
* **Advanced Subqueries & CTEs:** Benchmarking high-loyalty customers against market average order frequency.
* **Operational Metrics:** Calculating Category Return Rates and Payment Channel Success/Failure ratios.

---

## 📊 Power BI Dashboard & DAX Engineering
The Power BI report delivers real-time business visibility across three structured layers:

### Key DAX Measures Developed:
```dax
Total Revenue = SUM(Fact_Sales[GrossSales])

Total Cost = SUM(Fact_Sales[TotalCost])

Total Profit = SUM(Fact_Sales[NetProfit])

Profit Margin % = DIVIDE([Total Profit], [Total Revenue], 0)

Total Orders = DISTINCTCOUNT(Fact_Sales[OrderID])

AOV = DIVIDE([Total Revenue], [Total Orders], 0)

Return Rate % = DIVIDE(COUNT(Fact_Returns[ReturnKey]), COUNT(Fact_Sales[SalesKey]), 0)
```

### Dashboard Views:
1. **Executive Overview Page:** High-level KPI cards, Monthly Sales & Profit Trends, Sales Channel distributions, and Top Categories.
2. **Customer & Product Insights Page:** Top 10 Profitable Products, Customer Spending Tiers, Age Group Demographic Analysis, and Regional breakdown matrix.
3. **Operations & Returns Page:** Refund analysis by return reason, category loss benchmarking, and payment gateway health.

---

## 💡 Key Business Findings & Recommendations
1. **Pareto Principle in Inventory:** Top 20% of products generate over 70% of total company profit. Recommended implementing targeted restocking triggers for top SKUs.
2. **Return Rate Mitigation:** Apparel category showed the highest return volume primarily due to sizing discrepancies. Recommended integrating comprehensive interactive size guides on digital storefronts.
3. **Customer Retention:** The top 15% VIP customers account for significant repeat purchases. Recommended launching a dedicated tier-based loyalty reward program to improve Customer Lifetime Value (CLV).

---

## 📂 Repository Structure
```
├── sql/
│   ├── 01_star_schema_modeling.sql    # DDL & Transformation script to build Star Schema
│   └── 02_analytical_queries.sql      # 10 Business analytical queries
├── powerbi/
│   └── dax_measures.txt               # Complete list of DAX measures
├── docs/
│   └── executive_summary.md           # Business report & strategic insights
└── README.md                          # Project documentation
```

---

## 🚀 How to Replicate
1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/ecommerce-data-analysis.git
   ```
2. Open Microsoft SQL Server Management Studio (SSMS) and run `sql/01_star_schema_modeling.sql` against your database.
3. Run `sql/02_analytical_queries.sql` to execute the business analysis.
4. Open Power BI Desktop, connect to your SQL Server database, and load the 7 modeled tables to explore the dashboard.
