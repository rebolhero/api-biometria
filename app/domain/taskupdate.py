from datetime import datetime
from typing import Optional
from pydantic import BaseModel, constr

class UserCreate(BaseModel):
    name: constr(strip_whitespace=True, min_length=1)
    document: constr(strip_whitespace=True, min_length=1)

class UserResponse(BaseModel):
    id: str
    name: str
    document: str
    status: str
    created_at: Optional[datetime]
