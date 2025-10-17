import os
import psycopg2
import pandas as pd

conn = psycopg2.connect(
    host="localhost",
    port=5434,
    database="postgres",
    user="postgres",
    password="postgres"
)

cur = conn.cursor()
cur.execute("SET search_path TO instacart;")

folder_path = './archive'
selected_files = ["aisles.csv", "departments.csv"]

#for loop to iterate through files in folder
for filename in selected_files:
    file_path = os.path.join(folder_path, filename)
    table_name = os.path.splitext(filename)[0]  # e.g. products.csv → products

    if not os.path.exists(file_path):
        print(f"⚠️ File not found: {filename}")
        continue

    print(f"\n📥 Loading {filename} into table '{table_name}'...")

    with open(file_path, "r", encoding="utf-8") as f:
        next(f)  # skip header
        cur.copy_expert(
            f"COPY {table_name} FROM STDIN WITH CSV HEADER DELIMITER ','",
            f
        )
    conn.commit()
    print(f"✅ Done loading {table_name}")

cur.close()
conn.close()
print("close connection")