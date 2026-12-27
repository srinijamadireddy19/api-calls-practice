from fastapi import APIRouter, Depends, HTTPException, status
from student_api.Student_schema import StudentCreate, StudentResponse
from .models import Student
from sqlalchemy.orm import Session
from .database import get_db

router = APIRouter(prefix="/students", tags=["Students"])

@router.get("",response_model=list[StudentResponse])
def get_students(db:Session = Depends(get_db)):
    students = db.query(Student).all()
    
    if not students:
        return {"message": "No students found."} 
    else:
        return students

@router.get("/{student_id}", response_model=StudentResponse)
def get_student_by_id(student_id:int, db:Session = Depends(get_db)):
    try:
        student = db.query(Student).filter(
            Student.id == student_id
        ).first()
        
        if not student:
            raise HTTPException(
                status_code= status.HTTP_404_NOT_FOUND,
                detail="Student not found"
            )
        
        return student
    except Exception as e:
        print(e)
        
    
    
@router.post("", response_model=StudentResponse)
def createstudent(student: StudentCreate, db: Session = Depends(get_db)):
    try:
        
        student = Student(
            name = student.name,
            age = student.age,
            email = student.email,
            phno = student.phno
        )
    
    
        db.add(student)
        db.commit()
        db.refresh(student)
        
        return student
        
    except:
        db.rollback()
        raise