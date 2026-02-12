import psycopg2

conn = psycopg2.connect(
        host="localhost",
        database="DemoDB",   
        user="postgres",
        password="Hems@123",
        port="5432"
    )


cursor = conn.cursor()

cursor.execute("SELECT name, email, phone_number, course, dept FROM students")
rows = cursor.fetchall()

for row in rows:
    print(row)

cursor.close()
conn.close()
