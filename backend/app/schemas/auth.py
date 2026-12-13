
from pydantic import BaseModel, Field


class FarmerRegister(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    phone: str = Field(min_length=10, max_length=15)
    email: str | None = None
    password: str = Field(min_length=8)


class FarmerLogin(BaseModel):
    phone: str
    password: str


class FarmerPublic(BaseModel):
    id: int
    full_name: str
    phone: str
    email: str | None = None

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    farmer: FarmerPublic
