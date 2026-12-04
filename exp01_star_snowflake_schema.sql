1. AIM

To create and implement Star Schema and Snowflake Schema for a sample Retail Sales Data Mart using MySQL.

2. THEORY

A Data Warehouse is a system used to store large amounts of data for analysis and decision-making.

A Schema describes how data is organized in a database.

Star Schema:
- It contains one central Fact Table connected to multiple Dimension Tables.
- The Fact Table stores numerical information such as sales amount and quantity.
- Dimension Tables store details such as product, customer, store and date.
- It has a simple structure and requires fewer JOIN operations.
  
Snowflake Schema:
- It is an extension of the Star Schema.
- Dimension Tables are divided into smaller related tables.
- It reduces data duplication through normalization.
- It requires more JOIN operations.
  
Main difference:
Star Schema	Snowflake Schema
Simple structure	More complex structure
Less normalization	More normalization
More data duplication may occur	Less data duplication
Fewer JOIN operations	More JOIN operations

3. ALGORITHM
1. Start.
2. Select a retail business scenario.
3. Identify the required dimensions: Date, Product, Customer and Store.
4. Identify measures such as quantity and sales amount.
5. Create the Star Schema with one Fact Table and multiple Dimension Tables.
6. Define primary keys and foreign keys.
7. Insert sample records into the tables.
8. Create the Snowflake Schema by dividing dimensions into smaller related tables.
9. Insert sample records into the Snowflake tables.
10. Execute SQL queries using JOIN operations.
11. Compare both schemas.
12. Stop.

A) Star Schema – SQL Code
  
CREATE DATABASE Retail_Star;
USE Retail_Star;

-- Date Dimension
CREATE TABLE Dim_Date (
    date_id INT PRIMARY KEY,
    full_date DATE,
    month_name VARCHAR(15),
    quarter_no INT,
    year_no INT
);

-- Product Dimension
CREATE TABLE Dim_Product (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(50),
    category VARCHAR(30)
);

-- Customer Dimension
CREATE TABLE Dim_Customer (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(50),
    city VARCHAR(30)
);

-- Store Dimension
CREATE TABLE Dim_Store (
    store_id INT PRIMARY KEY,
    store_name VARCHAR(50),
    city VARCHAR(30),
    state_name VARCHAR(30)
);

-- Fact Table
CREATE TABLE Fact_Sales (
    sales_id INT PRIMARY KEY,
    date_id INT,
    product_id INT,
    customer_id INT,
    store_id INT,
    quantity INT,
    sales_amount DECIMAL(10,2),

    FOREIGN KEY (date_id)
    REFERENCES Dim_Date(date_id),

    FOREIGN KEY (product_id)
    REFERENCES Dim_Product(product_id),

    FOREIGN KEY (customer_id)
    REFERENCES Dim_Customer(customer_id),

    FOREIGN KEY (store_id)
    REFERENCES Dim_Store(store_id)
);

-- Insert Sample Data
INSERT INTO Dim_Date VALUES
(1, '2026-01-10', 'January', 1, 2026),
(2, '2026-02-15', 'February', 1, 2026);

INSERT INTO Dim_Product VALUES
(101, 'Laptop', 'Electronics'),
(102, 'Chair', 'Furniture');

INSERT INTO Dim_Customer VALUES
(201, 'Amit', 'Pune'),
(202, 'Neha', 'Mumbai');

INSERT INTO Dim_Store VALUES
(301, 'Pune Central', 'Pune', 'Maharashtra'),
(302, 'Mumbai Central', 'Mumbai', 'Maharashtra');

INSERT INTO Fact_Sales VALUES
(1, 1, 101, 201, 301, 2, 100000.00),
(2, 2, 102, 202, 302, 3, 15000.00);

-- Display Sales Information
SELECT
    p.product_name,
    p.category,
    SUM(f.quantity) AS total_quantity,
    SUM(f.sales_amount) AS total_sales
FROM Fact_Sales f
JOIN Dim_Product p
ON f.product_id = p.product_id
GROUP BY p.product_name, p.category;


B) Snowflake Schema – SQL Code
CREATE DATABASE Retail_Snowflake;
USE Retail_Snowflake;

-- Category Dimension
CREATE TABLE Dim_Category (
    category_id INT PRIMARY KEY,
    category_name VARCHAR(30)
);

-- Product Dimension
CREATE TABLE Dim_Product (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(50),
    category_id INT,
    FOREIGN KEY (category_id)
    REFERENCES Dim_Category(category_id)
);

-- Customer Dimension
CREATE TABLE Dim_Customer (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(50),
    city VARCHAR(30)
);

-- Country Dimension
CREATE TABLE Dim_Country (
    country_id INT PRIMARY KEY,
    country_name VARCHAR(30)
);

-- State Dimension
CREATE TABLE Dim_State (
    state_id INT PRIMARY KEY,
    state_name VARCHAR(30),
    country_id INT,
    FOREIGN KEY (country_id)
    REFERENCES Dim_Country(country_id)
);

-- City Dimension
CREATE TABLE Dim_City (
    city_id INT PRIMARY KEY,
    city_name VARCHAR(30),
    state_id INT,
    FOREIGN KEY (state_id)
    REFERENCES Dim_State(state_id)
);

-- Store Dimension
CREATE TABLE Dim_Store (
    store_id INT PRIMARY KEY,
    store_name VARCHAR(50),
    city_id INT,
    FOREIGN KEY (city_id)
    REFERENCES Dim_City(city_id)
);

-- Date Dimension
CREATE TABLE Dim_Date (
    date_id INT PRIMARY KEY,
    full_date DATE,
    month_name VARCHAR(15),
    quarter_no INT,
    year_no INT
);

-- Fact Table
CREATE TABLE Fact_Sales (
    sales_id INT PRIMARY KEY,
    date_id INT,
    product_id INT,
    customer_id INT,
    store_id INT,
    quantity INT,
    sales_amount DECIMAL(10,2),

    FOREIGN KEY (date_id)
    REFERENCES Dim_Date(date_id),

    FOREIGN KEY (product_id)
    REFERENCES Dim_Product(product_id),

    FOREIGN KEY (customer_id)
    REFERENCES Dim_Customer(customer_id),

    FOREIGN KEY (store_id)
    REFERENCES Dim_Store(store_id)
);

-- Insert Sample Data
INSERT INTO Dim_Category VALUES
(1, 'Electronics'),
(2, 'Furniture');

INSERT INTO Dim_Product VALUES
(101, 'Laptop', 1),
(102, 'Chair', 2);

INSERT INTO Dim_Customer VALUES
(201, 'Amit', 'Pune'),
(202, 'Neha', 'Mumbai');

INSERT INTO Dim_Country VALUES
(1, 'India');

INSERT INTO Dim_State VALUES
(1, 'Maharashtra', 1);

INSERT INTO Dim_City VALUES
(1, 'Pune', 1),
(2, 'Mumbai', 1);

INSERT INTO Dim_Store VALUES
(301, 'Pune Central', 1),
(302, 'Mumbai Central', 2);

INSERT INTO Dim_Date VALUES
(1, '2026-01-10', 'January', 1, 2026),
(2, '2026-02-15', 'February', 1, 2026);

INSERT INTO Fact_Sales VALUES
(1, 1, 101, 201, 301, 2, 100000.00),
(2, 2, 102, 202, 302, 3, 15000.00);

-- Display Sales Information
SELECT
    p.product_name,
    c.category_name,
    ci.city_name,
    st.state_name,
    SUM(f.quantity) AS total_quantity,
    SUM(f.sales_amount) AS total_sales
FROM Fact_Sales f

JOIN Dim_Product p
ON f.product_id = p.product_id

JOIN Dim_Category c
ON p.category_id = c.category_id

JOIN Dim_Store s
ON f.store_id = s.store_id

JOIN Dim_City ci
ON s.city_id = ci.city_id

JOIN Dim_State st
ON ci.state_id = st.state_id

GROUP BY
    p.product_name,
    c.category_name,
    ci.city_name,
    st.state_name;

