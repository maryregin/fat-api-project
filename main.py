# from fastapi import FastAPI
# from pydantic import BaseModel
# import sqlite3

# app = FastAPI()

# students = []

# conn = sqlite3.connect("students.db", check_same_thread=False)
# cursor = conn.cursor()

# cursor.execute("""
#                CREATE TABLE IF NOT EXISTS students(
#                id INTEGER PRIMARY KEY,
#                name TEXT,
#                age INTEGER
#                )
#                """)
# conn.commit()

# @app.get("/")
# def home():
#     return{"message":"Hello Regina"}

# class Student(BaseModel):
#     id: int
#     name: str
#     age: int

# @app.post("/students")
# def create_student(student: Student):
#     # students.append(student)
#     # return {"message": "student added"}
#     cursor.execute(
#         "INSERT INTO students VALUES (?, ?, ?)",
#         (student.id, student.name, student.age)
#     )
#     conn.commit()
#     return{"message": "student added"}


# @app.get("/students")
# def get_students():
#     # return students
#     cursor.execute("SELECT * FROM students")
#     data = cursor.fetchall()
#     return data

# @app.get("/student/{id}")
# def get_student(id: int):
#     # for student in students:
#     #     if student.id == id:
#     #         return student
#     # return {"error": "student not found"}
#     cursor.execute("SELECT * FROM students WHERE id=?", (id,))
#     data = cursor.fetchone()
#     return {"student":data}

# @app.delete("/student/{id}")
# def delete_student(id: int):
#     for student in students:
#         if student.id == id:
#             students.remove(student)
#             return {"message": "student deleted"}
#     return {"error": "student not found"}

# @app.put("/student/{id}")
# def update_student(id: int, updated_student: Student):
#     for index, student in enumerate(students):
#         if students.id == id:
#             students[index] = updated_student
#             return {"message": "Student updated"}
#     return{"error": "student not found"}


from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()

#  Database connection
conn = sqlite3.connect("students.db", check_same_thread=False)
cursor = conn.cursor()

#  Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER
)
""")
conn.commit()

#  Home API
@app.get("/")
def home():
    return {"message": "Hello Regina 👋"}

#  Pydantic Model
class Student(BaseModel):
    id: int
    name: str
    age: int

#  CREATE (POST)
@app.post("/students")
def create_student(student: Student):
    try:
        cursor.execute(
            "INSERT INTO students (id, name, age) VALUES (?, ?, ?)",
            (student.id, student.name, student.age)
        )
        conn.commit()
        return {"message": "Student added successfully"}
    except Exception as e:
        return {"error": str(e)}

#  READ ALL (GET)
@app.get("/students")
def get_students():
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    students_list = []
    for row in data:
        students_list.append({
            "id": row[0],
            "name": row[1],
            "age": row[2]
        })

    return {"students": students_list}

#  READ ONE (GET)
@app.get("/student/{id}")
def get_student(id: int):
    cursor.execute("SELECT * FROM students WHERE id=?", (id,))
    row = cursor.fetchone()

    if row:
        return {
            "id": row[0],
            "name": row[1],
            "age": row[2]
        }
    return {"message": "Student not found"}

#  UPDATE (PUT)
@app.put("/student/{id}")
def update_student(id: int, student: Student):
    cursor.execute(
        "UPDATE students SET name=?, age=? WHERE id=?",
        (student.name, student.age, id)
    )
    conn.commit()

    if cursor.rowcount == 0:
        return {"message": "Student not found"}

    return {"message": "Student updated successfully"}

#  DELETE (DELETE)
@app.delete("/student/{id}")
def delete_student(id: int):
    cursor.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()

    if cursor.rowcount == 0:
        return {"message": "Student not found"}

    return {"message": "Student deleted successfully"}


#  What you built

#  Real working CRUD API:

# POST → Add student
# GET → View students
# PUT → Update
# DELETE → Remove