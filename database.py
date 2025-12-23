import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="edutrack",
        password="Pragya@18",
        database="student_db"
    )
