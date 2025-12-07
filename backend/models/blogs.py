from pydantic import BaseModel
from typing import Optional

class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool] = False
    user_id: str

class Show_User_For_Blog(BaseModel):
    id: str
    name: str
    email: str
    role: str

class Show_Blog(BaseModel):
    id: str
    title: str
    body: str
    published: Optional[bool] = False
    user: Show_User_For_Blog
