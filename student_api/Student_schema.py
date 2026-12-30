from pydantic import BaseModel, Field, EmailStr, ConfigDict

class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    age: int = Field(gt=18, lt=60)
    email: EmailStr | None = None
    phno: str = Field(min_length=10, max_length=10)

class StudentUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    age: int | None = Field(default=None, gt=18, lt=60)
    email: EmailStr | None = Field(default=None)
    phno: str | None = Field(default=None, min_length=10, max_length=10)

class StudentReplace(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    age: int | None = Field(default=None, gt=18, lt=60)
    email: EmailStr | None = Field(default=None)
    phno: str | None = Field(default=None, min_length=10, max_length=10)


class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    email: str | None = None
    phno: str

    model_config = ConfigDict(from_attributes=True)
