'''
uvicorn student_api.main:app --reload
'''

from .database import SessionLocal, get_db
from .models import Student
from sqlalchemy.orm import Session
from fastapi import Depends, FastAPI
from .Students_router import router

app = FastAPI()

app.include_router(router)


#db = SessionLocal()

def retrieve_students():

    try:
        students = db.query(Student).all()
        
        for student in students:
            print(f"ID: {student.id}, Name: {student.name}, Age: {student.age}, Phone: {student.phno}")
            
        student = db.query(Student).filter(
            Student.id == '2'
        ).first()
        
        if not student:
            print("Student not found.")
        else:
            print(f"Student found: ID: {student.id}, Name: {student.name}, Age: {student.age}, Phone: {student.phno}")
            
        student = db.query(Student).filter(
            Student.age > 20
        ).all()
        
        if not student:
            print("No students found with age greater than 20.")
        else:
            print("Students with age greater than 20:")
            for s in student:
                print(f"ID: {s.id}, Name: {s.name}, Age: {s.age}, Phone: {s.phno}")
            
    finally:
        db.close()

def add_student():
    try:
        s = Student(
            name = "bbc",
            age = 22,
            phno = "4234567890"
        )
        
        db.add(s)
        db.commit()
        db.refresh(s)
        print(f"Student added with ID: {s.id}")
        
    except Exception as e:
        db.rollback()
        print(f"Error occurred: {e}")
        raise 

    finally:
        db.close()
   
def update_student():
    try:
        s = db.query(Student).filter(
            Student.id == 2
        ).first()
        
        if not s:
            print("Student not found.")
            return
        else:
            s.age = 21
            db.commit()
            
            db.refresh(s)
            
    finally:
        db.close()
 
def delete_Student():
    try:
        s = db.query(Student).filter(
            Student.id == 4
        ).first()
        
        if not s:
            print("Student not found.")
            return
        else:
            db.delete(s)
            db.commit()
            
    finally:
        db.close()

#add_student()
#delete_Student()       
#update_student()
#retrieve_students()
