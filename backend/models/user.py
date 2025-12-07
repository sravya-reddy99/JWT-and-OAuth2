from pydantic import BaseModel
from typing import Optional, List

class User(BaseModel):
    name: str
    email: str
    password: str
    role: str

class Show_Blog_For_User(BaseModel):
    id: str
    title: str
    body: str
    published: Optional[bool] = False

class Show_User(BaseModel):
    id: str
    name: str
    email: str
    role: str
    blogs: List[Show_Blog_For_User] = []