from fastapi import APIRouter, Depends, HTTPException, status
from student_api.Student_schema import StudentCreate, StudentResponse, StudentUpdate, StudentReplace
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

    student = db.query(Student).filter(
            Student.id == student_id
        ).first()
        
    if not student:
            raise HTTPException(
                status_code= status.HTTP_404_NOT_FOUND,
                detail="Student not found"
            )
        
    return student

    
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
    
@router.patch("/{student_id}", response_model=StudentResponse)
def update_student(student_id:int, student_details: StudentUpdate, db:Session = Depends(get_db)):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()
    
    if Student is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Student not found"
                            ) 
        
    update_data = student_details.model_dump(exclude_unset=True)
    
    if update_data is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Atleast one feild must be provided"
                            ) 
    
    for key, value in update_data.items():
        setattr(student, key, value)
        
    db.commit()
    db.refresh(student)
    
    return student

@router.put("/{student_id}", response_model=StudentResponse)
def replace_student(
    student_id:int,
    student_details:StudentReplace,
    db:Session = Depends(get_db)
):
    student = db.query(Student).filter(
        Student.id == student_id 
    ).first()
    
    if student is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Student not found"
                            )
        
    update_data = student_details.model_dump(exclude_unset=True)
    
    student.name = update_data.name
    student.age = update_data.age
    student.email = update_data.email
    
    db.commit()
    db.refresh(student)
    
    return student

@router.delete("/{student_id}")
def delete_student(student_id:int, db:Session = Depends(get_db)):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()
    
    if Student is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail="Student not found"
                                )  
            
    db.delete(student)
    db.commit()
    
    return "Student with id {student_id} id deleted"
    
