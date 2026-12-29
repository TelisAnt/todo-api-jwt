from pydantic import BaseModel, Field
class Credentials(BaseModel):
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", examples=["maria@example.com"])
    password: str = Field(min_length=6, examples=["secret1"])
class UserOut(BaseModel):
    id: int
    email: str
class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
