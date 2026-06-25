import sqlite3

DB_NAME = "students.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        gender TEXT,
        course TEXT,
        email TEXT,
        phone TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_student(name, age, gender, course, email, phone):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO students
    (name, age, gender, course, email, phone)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (name, age, gender, course, email, phone))

    conn.commit()
    conn.close()


def get_all_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    rows = cursor.fetchall()

    conn.close()

    return rows


def search_student(keyword):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM students
    WHERE name LIKE ?
    OR course LIKE ?
    """, ('%' + keyword + '%',
          '%' + keyword + '%'))

    rows = cursor.fetchall()

    conn.close()

    return rows


def update_student(
        student_id,
        name,
        age,
        gender,
        course,
        email,
        phone):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE students
    SET
        name=?,
        age=?,
        gender=?,
        course=?,
        email=?,
        phone=?
    WHERE id=?
    """,
    (
        name,
        age,
        gender,
        course,
        email,
        phone,
        student_id
    ))

    conn.commit()
    conn.close()


def delete_student(student_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    conn.commit()
    conn.close()


def get_total_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM students"
    )

    count = cursor.fetchone()[0]

    conn.close()

    return count


create_tables()