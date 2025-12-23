import mysql.connector

try:
    con = mysql.connector.connect(
        host="localhost",
        user="edutrack",
        password="Pragya@18",
        database="student_db"
    )
    print("✅ Database connected successfully")
    con.close()
except Exception as e:
    print("❌ Error:", e)
