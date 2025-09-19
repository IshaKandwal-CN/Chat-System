from pydantic import BaseModel

class UserBase(BaseModel):
    username: str
    email: str

# Input schema
class UserCreate(UserBase):
    pass

# Output schema (no password here!)
class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True  # tells Pydantic it can read from SQLAlchemy models
