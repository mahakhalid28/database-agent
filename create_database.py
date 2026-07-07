# create_database.py
# This script builds a small sample database with 3 connected tables.
# We only need to run this ONCE to set up our data.

import sqlite3

# Connect to (or create) a database file called sample.db
# If sample.db doesn't exist yet, SQLite creates it automatically.
conn = sqlite3.connect("sample.db")
cursor = conn.cursor()

# --- Table 1: customers ---
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY,      -- unique ID for each customer
    name TEXT NOT NULL,          -- customer's name (required)
    email TEXT,                  -- customer's email
    city TEXT,                   -- which city they're in
    country TEXT                 -- which country they're in
)
""")

# --- Table 2: products ---
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    price DECIMAL,
    stock INTEGER                -- how many units are available
)
""")

# --- Table 3: orders ---
# Notice customer_id: this is a "foreign key" that links each order
# back to a specific customer in the customers table.
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_id INTEGER,
    order_date TEXT,
    total_amount DECIMAL,
    status TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
)
""")

# --- Insert sample customers ---
customers = [
    (1, "John Doe", "john@email.com", "New York", "USA"),
    (2, "Jane Smith", "jane@email.com", "London", "UK"),
    (3, "Ali Hassan", "ali@email.com", "Lahore", "Pakistan"),
    (4, "Sara Khan", "sara@email.com", "Karachi", "Pakistan"),
]
cursor.executemany(
    "INSERT INTO customers (id, name, email, city, country) VALUES (?, ?, ?, ?, ?)",
    customers,
)

# --- Insert sample products ---
products = [
    (1, "Laptop", "Electronics", 999.99, 10),
    (2, "Mouse", "Electronics", 25.50, 100),
    (3, "Book", "Education", 15.00, 50),
]
cursor.executemany(
    "INSERT INTO products (id, name, category, price, stock) VALUES (?, ?, ?, ?, ?)",
    products,
)

# --- Insert sample orders ---
orders = [
    (1, 1, 1, "2024-01-15", 999.99, "completed"),
    (2, 2, 2, "2024-01-20", 25.50, "pending"),
    (3, 3, 3, "2024-02-01", 15.00, "completed"),
    (4, 4, 1, "2024-02-10", 999.99, "completed"),
]
cursor.executemany(
    "INSERT INTO orders (id, customer_id, product_id, order_date, total_amount, status) VALUES (?, ?, ?, ?, ?, ?)",
    orders,
)

# Save all changes to the file
conn.commit()

# Close the connection (good practice, frees up the file)
conn.close()

print(" Database created successfully with 3 tables: customers, products, orders")
