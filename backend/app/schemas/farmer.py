
from pydantic import BaseModel, ConfigDict, Field, EmailStr


class FarmerCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    phone: str = Field(min_length=10, max_length=15)
    email: EmailStr | None = None
    village: str | None = None
    district: str | None = None
    state: str | None = None


class FarmerUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=2, max_length=100)
    phone: str | None = Field(default=None, min_length=10, max_length=15)
    email: EmailStr | None = None
    village: str | None = None
    district: str | None = None
    state: str | None = None


class FarmerResponse(BaseModel):
    id: int
    full_name: str
    phone: str
    email: str | None
    village: str | None
    district: str | None
    state: str | None

    model_config = ConfigDict(from_attributes=True)
