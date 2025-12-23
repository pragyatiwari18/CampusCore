from database import get_connection

def add_student(name, course, email):
    con = get_connection()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO student (name, course, email) VALUES (%s,%s,%s)",
        (name, course, email)
    )
    con.commit()
    con.close()

def fetch_students():
    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM student ORDER BY id DESC")
    data = cur.fetchall()
    con.close()
    return data

def delete_student(student_id):
    con = get_connection()
    cur = con.cursor()
    cur.execute("DELETE FROM student WHERE id=%s", (student_id,))
    con.commit()
    con.close()
