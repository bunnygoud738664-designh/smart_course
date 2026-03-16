from pydantic import BaseModel, EmailStr
from typing import List, Optional
from enum import Enum

class SkillLevel(str, Enum):
    BEGINNER = "Beginner"
    INTERMEDIATE = "Intermediate"
    ADVANCED = "Advanced"

class CourseBase(BaseModel):
    title: str
    provider: str
    price: str
    level: SkillLevel
    rating: float
    url: str
    has_certificate: bool
    category: str

class CourseCreate(CourseBase):
    pass

class Course(CourseBase):
    id: int

    class Config:
        from_attributes = True

class UserBase(BaseModel):
    username: str
    email: EmailStr
    skill_level: SkillLevel

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    saved_courses: List[int] = []

    class Config:
        from_attributes = True

class SearchQuery(BaseModel):
    prompt: str
    level: Optional[SkillLevel] = None
    budget: Optional[str] = None # "Free" or "Paid" or None
    has_certificate: Optional[bool] = None
