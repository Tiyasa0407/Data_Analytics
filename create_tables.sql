
CREATE DATABASE retail_db;

CREATE TABLE sales (
    TransactionID INT,
    TransactionTime DATETIME,
    ItemCode VARCHAR(20),
    ItemDescription VARCHAR(255),
    NumberOfItemsPurchased INT,
    CostPerItem DECIMAL(10,2),
    Country VARCHAR(50)
);
