from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    mail: str
    username: str
    age: int
    firstName: str
    lastName: str
    middleName: Optional[str] = None
    Salary: Optional[int] = None
    
class UserResponse(BaseModel):
    id: str
    mail: str
    username: str
    age: int
    firstName: str
    lastName: str
    middleName: Optional[str] = None
    Salary: Optional[int] = None

    class Config:
        from_attributes = True