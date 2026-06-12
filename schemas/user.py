from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    age: int
    password: str


class UserLogin(BaseModel):
    name: str
    password: str


# ADD 
class User(BaseModel):
    name: str
    age: int