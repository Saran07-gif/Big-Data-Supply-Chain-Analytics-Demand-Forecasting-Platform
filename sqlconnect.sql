USE supply_chain;
USE supply_chain;

-- Sales Table
CREATE TABLE IF NOT EXISTS sales (
    sale_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT,
    product_name VARCHAR(100),
    category VARCHAR(50),
    quantity INT,
    unit_price DECIMAL(10,2),
    total_amount DECIMAL(10,2),
    sale_date DATE,
    region VARCHAR(50)
);

-- Inventory Table
CREATE TABLE IF NOT EXISTS inventory (
    inventory_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT,
    product_name VARCHAR(100),
    stock_quantity INT,
    reorder_level INT,
    warehouse VARCHAR(100),
    last_updated DATE
);

-- Procurement Table
CREATE TABLE IF NOT EXISTS procurement (
    procurement_id INT AUTO_INCREMENT PRIMARY KEY,
    supplier_name VARCHAR(100),
    product_id INT,
    product_name VARCHAR(100),
    quantity INT,
    purchase_price DECIMAL(10,2),
    purchase_date DATE
);

-- Shipment Table
CREATE TABLE IF NOT EXISTS shipment (
    shipment_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT,
    product_name VARCHAR(100),
    quantity INT,
    source VARCHAR(100),
    destination VARCHAR(100),
    shipment_status VARCHAR(50),
    shipment_date DATE
);

