from pydantic import BaseModel, Field, EmailStr, ConfigDict

class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    age : int = Field(gt=18, lt=60)
    email: EmailStr
    phno: str = Field(min_length=10, max_length=10)
    
class StudentResponse(BaseModel):
    id: int
    name: str = Field(min_length=2, max_length=100)
    age : int = Field(gt=18, lt=60)
    email: EmailStr
    phno: str = Field(min_length=10, max_length=10)
    
    model_config = ConfigDict(from_attributes=True)