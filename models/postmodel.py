from typing import Optional
from pydantic import BaseModel

class PostCreate(BaseModel):
    title: str
    description: Optional[str] = None
    userId: str
    
class PostResponse(BaseModel):
    id: str
    title: str
    description: Optional[str] = None
    userId: str
    
    class Config:
        from_attributes = True