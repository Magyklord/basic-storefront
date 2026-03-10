import sqlite3

conn = sqlite3.connect("store.db")
cur = conn.cursor()

products = [
    ("Laptop", 50000, 10, "Gaming laptop"),
    ("Mouse", 500, 50, "Wireless mouse"),
    ("Keyboard", 1500, 30, "Mechanical keyboard"),
    ("Monitor", 12000, 15, "24 inch monitor")
]

cur.executemany("""
INSERT INTO products (name, price, stock, description)
VALUES (?, ?, ?, ?)
""", products)

conn.commit()
conn.close()

print("Products inserted")