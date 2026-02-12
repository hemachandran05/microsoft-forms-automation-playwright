import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="DemoDB",   
        user="postgres",
        password="Hems@123",
        port="5432"
    )

    print("Database connected successfully")

except Exception as e:
    print("Error while connecting:", e)
