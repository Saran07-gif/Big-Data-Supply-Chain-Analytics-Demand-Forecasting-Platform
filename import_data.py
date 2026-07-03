import pandas as pd
import pymysql

# ===============================
# MySQL Database Connection
# ===============================
connection = pymysql.connect(
    host="localhost",
    user="root",
    password="12345",
    database="supply_chain",
    charset="utf8mb4"
)

cursor = connection.cursor()

# ===============================
# Import Sales Data
# ===============================
sales = pd.read_csv("dataset/sales.csv")

for _, row in sales.iterrows():
    cursor.execute("""
        INSERT INTO sales
        (product_id, product_name, category, quantity,
         unit_price, total_amount, sale_date, customer_city)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """, (
        row["product_id"],
        row["product_name"],
        row["category"],
        row["quantity"],
        row["unit_price"],
        row["total_amount"],
        row["sale_date"],
        row["customer_city"]
    ))

connection.commit()
print("Sales data imported successfully!")

# ===============================
# Import Inventory Data
# ===============================
inventory = pd.read_csv("dataset/inventory.csv")

for _, row in inventory.iterrows():
    cursor.execute("""
        INSERT INTO inventory
        (product_id, product_name, stock_quantity,
         reorder_level, warehouse, last_updated)
        VALUES (%s,%s,%s,%s,%s,%s)
    """, (
        row["product_id"],
        row["product_name"],
        row["stock_quantity"],
        row["reorder_level"],
        row["warehouse"],
        row["last_updated"]
    ))

connection.commit()
print("Inventory data imported successfully!")

# ===============================
# Import Procurement Data
# ===============================
procurement = pd.read_csv("dataset/procurement.csv")

for _, row in procurement.iterrows():
    cursor.execute("""
        INSERT INTO procurement
        (supplier_name, product_id, product_name,
         quantity, purchase_price, purchase_date)
        VALUES (%s,%s,%s,%s,%s,%s)
    """, (
        row["supplier_name"],
        row["product_id"],
        row["product_name"],
        row["quantity"],
        row["purchase_price"],
        row["purchase_date"]
    ))

connection.commit()
print("Procurement data imported successfully!")

# ===============================
# Import Shipment Data
# ===============================
shipment = pd.read_csv("dataset/shipment.csv")

for _, row in shipment.iterrows():
    cursor.execute("""
        INSERT INTO shipment
        (order_id, product_id, shipment_status,
         shipment_date, delivery_date, transport_mode)
        VALUES (%s,%s,%s,%s,%s,%s)
    """, (
        row["order_id"],
        row["product_id"],
        row["shipment_status"],
        row["shipment_date"],
        row["delivery_date"],
        row["transport_mode"]
    ))

connection.commit()
print("Shipment data imported successfully!")

cursor.close()
connection.close()

print("\nAll datasets imported successfully!")