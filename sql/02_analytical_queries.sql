-- ========================================================
-- E-Commerce Strategic Business Analysis Queries
-- Technologies: Microsoft SQL Server (T-SQL)
-- Author: Data Analytics Team
-- ========================================================

-- --------------------------------------------------------
-- Business Question 1: Overall Financial & Sales KPIs
-- Concept: Aggregate functions (COUNT, SUM, AVG, ROUND)
-- --------------------------------------------------------
SELECT 
    COUNT(DISTINCT OrderID) AS TotalOrders,
    COUNT(DISTINCT CustomerID) AS TotalCustomers,
    SUM(Quantity) AS TotalUnitsSold,
    FORMAT(SUM(GrossSales), 'C0') AS TotalRevenue,
    FORMAT(SUM(TotalCost), 'C0') AS TotalCost,
    FORMAT(SUM(NetProfit), 'C0') AS TotalNetProfit,
    ROUND((SUM(NetProfit) / NULLIF(SUM(GrossSales), 0)) * 100, 2) AS OverallProfitMarginPct
FROM Fact_Sales;
GO

-- --------------------------------------------------------
-- Business Question 2: Top 10 Most Profitable Products
-- Concept: Multi-table INNER JOIN, GROUP BY, ORDER BY DESC
-- --------------------------------------------------------
SELECT TOP 10
    p.ProductID,
    p.ProductName,
    p.Category,
    p.Brand,
    SUM(s.Quantity) AS UnitsSold,
    ROUND(SUM(s.GrossSales), 2) AS TotalRevenue,
    ROUND(SUM(s.NetProfit), 2) AS TotalProfit,
    ROUND((SUM(s.NetProfit) / NULLIF(SUM(s.GrossSales), 0)) * 100, 2) AS ProfitMarginPct
FROM Fact_Sales s
JOIN Dim_Products p ON s.ProductID = p.ProductID
GROUP BY p.ProductID, p.ProductName, p.Category, p.Brand
ORDER BY TotalProfit DESC;
GO

-- --------------------------------------------------------
-- Business Question 3: Customer Spending Tiers (RFM Segmentation)
-- Concept: CTE (Common Table Expression), CASE WHEN
-- --------------------------------------------------------
WITH CustomerSpend AS (
    SELECT 
        c.CustomerID,
        c.FullName,
        c.Country,
        SUM(s.GrossSales) AS TotalSpent,
        COUNT(DISTINCT s.OrderID) AS OrderCount
    FROM Dim_Customers c
    JOIN Fact_Sales s ON c.CustomerID = s.CustomerID
    GROUP BY c.CustomerID, c.FullName, c.Country
)
SELECT 
    CustomerID,
    FullName,
    Country,
    OrderCount,
    ROUND(TotalSpent, 2) AS TotalSpent,
    CASE 
        WHEN TotalSpent >= 10000 THEN 'VIP Tier'
        WHEN TotalSpent >= 5000  THEN 'Gold Tier'
        WHEN TotalSpent >= 2000  THEN 'Silver Tier'
        ELSE 'Bronze Tier'
    END AS CustomerTier
FROM CustomerSpend
ORDER BY TotalSpent DESC;
GO

-- --------------------------------------------------------
-- Business Question 4: High-Performing Categories using HAVING
-- Concept: GROUP BY with aggregate HAVING filter
-- --------------------------------------------------------
SELECT 
    p.Category,
    COUNT(DISTINCT s.OrderID) AS TotalOrders,
    SUM(s.Quantity) AS TotalQuantity,
    ROUND(SUM(s.GrossSales), 2) AS TotalSales,
    ROUND(AVG(s.NetProfit), 2) AS AvgProfitPerItem
FROM Fact_Sales s
JOIN Dim_Products p ON s.ProductID = p.ProductID
GROUP BY p.Category
HAVING SUM(s.GrossSales) > 500000 AND AVG(s.NetProfit) > 50
ORDER BY TotalSales DESC;
GO

-- --------------------------------------------------------
-- Business Question 5: Monthly Sales and Profit Trend Analysis
-- Concept: Date Dimension JOIN, Time Intelligence grouping
-- --------------------------------------------------------
SELECT 
    d.[Year],
    d.[Month],
    d.MonthShortName,
    COUNT(DISTINCT s.OrderID) AS TotalOrders,
    ROUND(SUM(s.GrossSales), 2) AS MonthlyRevenue,
    ROUND(SUM(s.NetProfit), 2) AS MonthlyProfit
FROM Fact_Sales s
JOIN Dim_Date d ON s.OrderDate = d.FullDate
GROUP BY d.[Year], d.[Month], d.MonthShortName
ORDER BY d.[Year], d.[Month];
GO

-- --------------------------------------------------------
-- Business Question 6: High-Frequency Repeat Buyers vs Platform Avg
-- Concept: Nested Subquery inside HAVING clause
-- --------------------------------------------------------
SELECT 
    c.CustomerID,
    c.FullName,
    c.City,
    c.CustomerSegment,
    COUNT(DISTINCT s.OrderID) AS CustomerOrderCount,
    ROUND(SUM(s.GrossSales), 2) AS TotalSpend
FROM Dim_Customers c
JOIN Fact_Sales s ON c.CustomerID = s.CustomerID
GROUP BY c.CustomerID, c.FullName, c.City, c.CustomerSegment
HAVING COUNT(DISTINCT s.OrderID) > (
    SELECT AVG(OrderCount * 1.0)
    FROM (
        SELECT CustomerID, COUNT(DISTINCT OrderID) AS OrderCount
        FROM Fact_Sales
        GROUP BY CustomerID
    ) AS SubTable
)
ORDER BY CustomerOrderCount DESC;
GO

-- --------------------------------------------------------
-- Business Question 7: Product Return Rate & Losses by Category
-- Concept: Fact-to-Fact Relationship via Dim_Products
-- --------------------------------------------------------
SELECT 
    p.Category,
    COUNT(DISTINCT s.OrderItemID) AS TotalItemsSold,
    COUNT(DISTINCT r.ReturnID) AS TotalItemsReturned,
    ROUND((COUNT(DISTINCT r.ReturnID) * 100.0) / NULLIF(COUNT(DISTINCT s.OrderItemID), 0), 2) AS ReturnRatePct,
    ROUND(ISNULL(SUM(r.RefundAmount), 0), 2) AS TotalRefundedAmount
FROM Dim_Products p
JOIN Fact_Sales s ON p.ProductID = s.ProductID
LEFT JOIN Fact_Returns r ON s.OrderID = r.OrderID AND s.ProductID = r.ProductID
GROUP BY p.Category
ORDER BY ReturnRatePct DESC;
GO

-- --------------------------------------------------------
-- Business Question 8: Promotional Impact vs Regular Sales
-- Concept: Categorization via CASE WHEN and Conditional Metrics
-- --------------------------------------------------------
SELECT 
    CASE 
        WHEN s.PromotionID IS NULL OR s.PromotionID = 'PR000' OR s.PromotionID = 'None' THEN 'Without Promotion'
        ELSE 'With Promotion'
    END AS PromotionStatus,
    COUNT(DISTINCT s.OrderID) AS TotalOrders,
    SUM(s.Quantity) AS TotalUnitsSold,
    ROUND(SUM(s.GrossSales), 2) AS TotalRevenue,
    ROUND(AVG(s.GrossSales), 2) AS AvgOrderValue,
    ROUND((SUM(s.NetProfit) / NULLIF(SUM(s.GrossSales), 0)) * 100, 2) AS ProfitMarginPct
FROM Fact_Sales s
GROUP BY 
    CASE 
        WHEN s.PromotionID IS NULL OR s.PromotionID = 'PR000' OR s.PromotionID = 'None' THEN 'Without Promotion'
        ELSE 'With Promotion'
    END;
GO

-- --------------------------------------------------------
-- Business Question 9: Payment Channel Breakdown & Success Rates
-- Concept: Pivot metrics on Fact_Payments
-- --------------------------------------------------------
SELECT 
    PaymentMethod,
    COUNT(PaymentKey) AS TransactionCount,
    ROUND(SUM(AmountPaid), 2) AS TotalCollectedAmount,
    SUM(CASE WHEN PaymentStatus = 'Completed' OR PaymentStatus = 'Success' THEN 1 ELSE 0 END) AS SuccessfulTransactions,
    SUM(CASE WHEN PaymentStatus IN ('Failed', 'Cancelled', 'Declined') THEN 1 ELSE 0 END) AS FailedTransactions,
    ROUND(
        (SUM(CASE WHEN PaymentStatus = 'Completed' OR PaymentStatus = 'Success' THEN 1 ELSE 0 END) * 100.0) 
        / COUNT(PaymentKey), 2
    ) AS SuccessRatePct
FROM Fact_Payments
GROUP BY PaymentMethod
ORDER BY TotalCollectedAmount DESC;
GO

-- --------------------------------------------------------
-- Business Question 10: Performance by Sales Channel
-- Concept: Multidimensional Channel profitability comparison
-- --------------------------------------------------------
SELECT 
    SalesChannel,
    COUNT(DISTINCT OrderID) AS TotalOrders,
    SUM(Quantity) AS TotalUnitsSold,
    ROUND(SUM(GrossSales), 2) AS TotalRevenue,
    ROUND(SUM(NetProfit), 2) AS TotalProfit,
    ROUND(AVG(ShippingFee), 2) AS AvgShippingFee,
    ROUND((SUM(NetProfit) / NULLIF(SUM(GrossSales), 0)) * 100, 2) AS ProfitMarginPct
FROM Fact_Sales
GROUP BY SalesChannel
ORDER BY TotalProfit DESC;
GO
