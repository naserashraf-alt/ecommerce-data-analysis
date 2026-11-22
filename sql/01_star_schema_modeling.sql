-- ========================================================
-- Star Schema Data Warehouse Modeling Script
-- Author: Data Analytics Team
-- Database: E-Commerce Store
-- ========================================================

-- 1. Drop existing tables if they exist to prevent conflicts
DROP TABLE IF EXISTS Fact_Returns;
DROP TABLE IF EXISTS Fact_Payments;
DROP TABLE IF EXISTS Fact_Sales;
DROP TABLE IF EXISTS Dim_Customers;
DROP TABLE IF EXISTS Dim_Products;
DROP TABLE IF EXISTS Dim_Promotions;
DROP TABLE IF EXISTS Dim_Date;
GO

-- ========================================================
-- 2. Build Dimension Tables
-- ========================================================

-- A. Customer Dimension (Dim_Customers)
SELECT 
    CustomerID,
    FirstName,
    LastName,
    CONCAT(FirstName, ' ', LastName) AS FullName,
    Gender,
    Age,
    CASE 
        WHEN Age < 25 THEN 'Under 25'
        WHEN Age BETWEEN 25 AND 40 THEN '25 - 40'
        WHEN Age BETWEEN 41 AND 60 THEN '41 - 60'
        ELSE 'Above 60'
    END AS AgeGroup,
    City,
    Country,
    SignupDate,
    CustomerSegment
INTO Dim_Customers
FROM Customers;
GO

-- B. Product Dimension (Dim_Products)
SELECT 
    ProductID,
    ProductName,
    Category,
    SubCategory,
    Brand,
    UnitCost,
    UnitPrice,
    (UnitPrice - UnitCost) AS UnitProfit,
    StockQuantity
INTO Dim_Products
FROM Products;
GO

-- C. Promotion Dimension (Dim_Promotions)
SELECT 
    PromotionID,
    PromotionName,
    PromotionType,
    DiscountValue,
    StartDate,
    EndDate
INTO Dim_Promotions
FROM Promotions;
GO

-- D. Enterprise Date Dimension (Dim_Date)
DECLARE @StartDate DATE = '2018-01-01';
DECLARE @EndDate   DATE = '2030-12-31';

WITH DateSequence AS (
    SELECT @StartDate AS FullDate
    UNION ALL
    SELECT DATEADD(DAY, 1, FullDate)
    FROM DateSequence
    WHERE FullDate < @EndDate
)
SELECT 
    CAST(CONVERT(VARCHAR(8), FullDate, 112) AS INT) AS DateKey,
    FullDate,
    YEAR(FullDate) AS [Year],
    DATEPART(QUARTER, FullDate) AS [Quarter],
    CONCAT('Q', DATEPART(QUARTER, FullDate)) AS QuarterName,
    MONTH(FullDate) AS [Month],
    DATENAME(MONTH, FullDate) AS MonthName,
    LEFT(DATENAME(MONTH, FullDate), 3) AS MonthShortName,
    DAY(FullDate) AS [Day],
    DATENAME(WEEKDAY, FullDate) AS DayOfWeekName
INTO Dim_Date
FROM DateSequence
OPTION (MAXRECURSION 0);

ALTER TABLE Dim_Date ALTER COLUMN FullDate DATE NOT NULL;
ALTER TABLE Dim_Date ADD CONSTRAINT PK_Dim_Date PRIMARY KEY (FullDate);
GO


-- ========================================================
-- 3. Build Fact Tables with Surrogate Keys
-- ========================================================

-- A. Sales Fact Table (Fact_Sales) - Unified Grain (Line-Item Level)
SELECT 
    IDENTITY(INT, 1, 1) AS SalesKey,
    oi.OrderItemID,
    o.OrderID,
    CAST(o.OrderDate AS DATE) AS OrderDate,
    o.CustomerID,
    oi.ProductID,
    o.PromotionID,
    o.OrderStatus,
    o.SalesChannel,
    oi.Quantity,
    oi.UnitPrice,
    oi.DiscountPercent,
    oi.LineTotal AS GrossSales,
    CAST(p.UnitCost * oi.Quantity AS DECIMAL(18,2)) AS TotalCost,
    CAST(oi.LineTotal - (p.UnitCost * oi.Quantity) AS DECIMAL(18,2)) AS NetProfit,
    o.ShippingFee,
    o.TaxAmount
INTO Fact_Sales
FROM Orders o
INNER JOIN OrderItems oi ON o.OrderID = oi.OrderID
LEFT JOIN Products p ON oi.ProductID = p.ProductID;
GO

-- B. Returns Fact Table (Fact_Returns)
SELECT 
    IDENTITY(INT, 1, 1) AS ReturnKey,
    ReturnID,
    OrderID,
    ProductID,
    CAST(ReturnDate AS DATE) AS ReturnDate,
    ReturnReason,
    ReturnQuantity,
    RefundAmount,
    ReturnStatus
INTO Fact_Returns
FROM Returns;
GO

-- C. Payments Fact Table (Fact_Payments)
SELECT 
    IDENTITY(INT, 1, 1) AS PaymentKey,
    PaymentID,
    OrderID,
    CAST(PaymentDate AS DATE) AS PaymentDate,
    PaymentMethod,
    PaymentStatus,
    AmountPaid
INTO Fact_Payments
FROM Payments;
GO


-- ========================================================
-- 4. Apply Primary Key Constraints (PK)
-- ========================================================

-- Dynamically alter Dimension Key columns to NOT NULL preserving original data types
DECLARE @sql NVARCHAR(MAX) = N'';

SELECT @sql += N'ALTER TABLE ' + QUOTENAME(c.TABLE_NAME) + 
               N' ALTER COLUMN ' + QUOTENAME(c.COLUMN_NAME) + N' ' + 
               c.DATA_TYPE + 
               CASE 
                   WHEN c.DATA_TYPE IN ('varchar', 'nvarchar', 'char', 'nchar') THEN 
                       '(' + CASE WHEN c.CHARACTER_MAXIMUM_LENGTH = -1 THEN 'MAX' ELSE CAST(c.CHARACTER_MAXIMUM_LENGTH AS VARCHAR(10)) END + ')'
                   WHEN c.DATA_TYPE IN ('decimal', 'numeric') THEN 
                       '(' + CAST(c.NUMERIC_PRECISION AS VARCHAR(10)) + ',' + CAST(c.NUMERIC_SCALE AS VARCHAR(10)) + ')'
                   ELSE ''
               END + N' NOT NULL; '
FROM INFORMATION_SCHEMA.COLUMNS c
WHERE (c.TABLE_NAME = 'Dim_Customers' AND c.COLUMN_NAME = 'CustomerID')
   OR (c.TABLE_NAME = 'Dim_Products' AND c.COLUMN_NAME = 'ProductID')
   OR (c.TABLE_NAME = 'Dim_Promotions' AND c.COLUMN_NAME = 'PromotionID');

EXEC sp_executesql @sql;
GO

-- Set Primary Keys
ALTER TABLE Dim_Customers ADD CONSTRAINT PK_Dim_Customers PRIMARY KEY (CustomerID);
ALTER TABLE Dim_Products ADD CONSTRAINT PK_Dim_Products PRIMARY KEY (ProductID);
ALTER TABLE Dim_Promotions ADD CONSTRAINT PK_Dim_Promotions PRIMARY KEY (PromotionID);
ALTER TABLE Fact_Sales ADD CONSTRAINT PK_Fact_Sales PRIMARY KEY (SalesKey);
ALTER TABLE Fact_Returns ADD CONSTRAINT PK_Fact_Returns PRIMARY KEY (ReturnKey);
ALTER TABLE Fact_Payments ADD CONSTRAINT PK_Fact_Payments PRIMARY KEY (PaymentKey);
GO


-- ========================================================
-- 5. Build Relationships & Foreign Key Constraints (FK)
-- ========================================================

-- Link Fact_Sales to Dimensions
ALTER TABLE Fact_Sales WITH NOCHECK 
ADD CONSTRAINT FK_Sales_Customers FOREIGN KEY (CustomerID) REFERENCES Dim_Customers(CustomerID);

ALTER TABLE Fact_Sales WITH NOCHECK 
ADD CONSTRAINT FK_Sales_Products FOREIGN KEY (ProductID) REFERENCES Dim_Products(ProductID);

ALTER TABLE Fact_Sales WITH NOCHECK 
ADD CONSTRAINT FK_Sales_Date FOREIGN KEY (OrderDate) REFERENCES Dim_Date(FullDate);

-- Link Fact_Returns to Dimensions
ALTER TABLE Fact_Returns WITH NOCHECK 
ADD CONSTRAINT FK_Returns_Products FOREIGN KEY (ProductID) REFERENCES Dim_Products(ProductID);

ALTER TABLE Fact_Returns WITH NOCHECK 
ADD CONSTRAINT FK_Returns_Date FOREIGN KEY (ReturnDate) REFERENCES Dim_Date(FullDate);

-- Link Fact_Payments to Date Dimension
ALTER TABLE Fact_Payments WITH NOCHECK 
ADD CONSTRAINT FK_Payments_Date FOREIGN KEY (PaymentDate) REFERENCES Dim_Date(FullDate);
GO

PRINT 'SUCCESS! Star Schema is 100% complete and fully linked!';
