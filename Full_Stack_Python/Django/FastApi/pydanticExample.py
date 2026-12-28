from pydantic import BaseModel
from typing import Optional

class User(BaseModel):
    name: str
    age: int
    email: str
    city: Optional[str] = None

user = User(
    name = "Prateek",
    # age = "22", # pydantic automatically converts the string to int if the field is defined as int
    age = 22,
    email = "test@gmail.com"
)

print(user)    