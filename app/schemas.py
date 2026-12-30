from pydantic import BaseModel, ConfigDict, Field
class TodoIn(BaseModel):
    title: str = Field(min_length=1, max_length=255, examples=["Shopping"])
class ItemIn(BaseModel):
    name: str = Field(min_length=1, max_length=255, examples=["Milk"])
    done: bool = False
class ItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    done: bool
class TodoOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    created_by: int
    items: list[ItemOut]
class Credentials(BaseModel):
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", examples=["maria@example.com"])
    password: str = Field(min_length=6, examples=["secret1"])
class UserOut(BaseModel):
    id: int
    email: str
class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
