import sqlite3
import pandas as pd
import os

# Path setup
import os
import pandas as pd

# Go to parent folder (agriculturecrops)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data_path = os.path.join(BASE_DIR, "data.csv")

print("Looking for file at:", data_path)

df = pd.read_csv(data_path)

# Connect DB
import os
import sqlite3
import pandas as pd

# Get base folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# File paths
data_path = os.path.join(BASE_DIR, "data.csv")
db_path = os.path.join(BASE_DIR, "database.db")   # ✅ ADD THIS LINE

print("Looking for file at:", data_path)

# Load CSV
df = pd.read_csv(data_path)

# Create DB connection
conn = sqlite3.connect(db_path)

# Save data
df.to_sql("prices", conn, if_exists="replace", index=False)

conn.close()

print("✅ Database created successfully!")
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create table
cursor.execute("DROP TABLE IF EXISTS prices")

cursor.execute("""
CREATE TABLE prices (
    state TEXT,
    commodity TEXT,
    min_price REAL,
    max_price REAL,
    modal_price REAL,
    price_date TEXT
)
""")

# Load CSV
print("Looking for file at:", data_path)
df = pd.read_csv(data_path)

# Insert data
for _, row in df.iterrows():
    cursor.execute("""
    INSERT INTO prices (state, commodity, min_price, max_price, modal_price, price_date)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        row["STATE"],
        row["Commodity"],
        row["Min_Price"],
        row["Max_Price"],
        row["Modal_Price"],
        row["Price Date"]
    ))

conn.commit()
conn.close()

print("✅ Database created and data inserted!")