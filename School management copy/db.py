import pyodbc
import os

SERVER = r"DELL\SQLEXPRESS"
DATABASE = "school"

def get_connection():
    # Connect to master DB and create school DB if it doesn't exist
    conn = pyodbc.connect(
        f"DRIVER={{SQL Server}};SERVER={SERVER};DATABASE=master;Trusted_Connection=yes;"
    )
    cursor = conn.cursor()
    cursor.execute(f"""
        IF NOT EXISTS(SELECT * FROM sys.databases WHERE name='{DATABASE}')
        CREATE DATABASE {DATABASE}
    """)
    conn.commit()
    conn.close()

    # Connect to SchoolDB
    conn = pyodbc.connect(
        f"DRIVER={{SQL Server}};SERVER={SERVER};DATABASE={DATABASE};Trusted_Connection=yes;"
    )

    # Create Students table if it doesn't exist
    cursor = conn.cursor()
    cursor.execute("""
        IF NOT EXISTS (
            SELECT * FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_NAME = 'Students'
        )
        CREATE TABLE Students (
            Id INT PRIMARY KEY,
            RollNo NVARCHAR(50),
            Name NVARCHAR(100),
            Phone NVARCHAR(20),
            CourseName NVARCHAR(50),
            Gender NVARCHAR(10),
            TuitionFee DECIMAL(10,2),
            Email NVARCHAR(100),
            PhotoPath NVARCHAR(255)
        )
    """)
    conn.commit()
    return conn

def add_student(student_data, photo_path):
    conn = get_connection()
    cursor = conn.cursor()

    # Store file path instead of raw image
    photo_path_to_store = os.path.abspath(photo_path)

    cursor.execute("""
        INSERT INTO Students (Id, RollNo, Name, Phone, CourseName, Gender, TuitionFee, Email, PhotoPath)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        student_data["Id"], student_data["RollNo"], student_data["Name"], student_data["Phone"],
        student_data["CourseName"], student_data["Gender"], student_data["TuitionFee"],
        student_data["Email"], photo_path_to_store
    ))

    conn.commit()
    conn.close()

def search_student(search_by, value):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM Students WHERE {search_by} = ?", (value,))
    row = cursor.fetchone()
    conn.close()
    return row


