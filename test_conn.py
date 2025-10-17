import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        port=5434,
        database="postgres",
        user="postgres",
        password="postgres"
    )
    print("Connected to PostgreSQL!")

    #create new database connection object - acts as an interface for executing SQL queries
    cur = conn.cursor()

    cur.execute("SET search_path TO instacart;")
    cur.execute("SELECT current_database();")
    cur.execute("SELECT current_schema();")
    cur.execute("SELECT * FROM instacart.products;")
    
    rows = cur.fetchall()
    for row in rows:
        print(row)

    cur.close()
    conn.close()

    print("Connection closed.")

except Exception as e:
    print("Something went wrong!")
    print(e)
