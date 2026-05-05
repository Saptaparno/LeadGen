from pydantic import BaseModel, Field
from typing import Optional
from models.FolderRequest import GetFoldersList

class UserDetails(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: str = Field(..., pattern=r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$')
    password: str = Field(min_length=6, max_length=128)
    folders: list[GetFoldersList]

class UserLoginRequest(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    password: str

class UserLoginResponse(BaseModel):
    message: str
    username: str
    email: str
    token: str   
