
from pydantic import BaseModel, ConfigDict, Field

class FarmCreate(BaseModel):
    farm_name: str = Field(min_length=2, max_length=100)
    location: str = Field(min_length=2, max_length=200)
    area_acres: float = Field(gt=0)
    farmer_id: int = Field(gt=0)

class FarmUpdate(BaseModel):
    farm_name: str | None = Field(default=None, min_length=2, max_length=100)
    location: str | None = Field(default=None, min_length=2, max_length=200)
    area_acres: float | None = Field(default=None, gt=0)

class FarmResponse(BaseModel):
    id: int
    farm_name: str
    location: str
    area_acres: float
    farmer_id: int

    model_config = ConfigDict(from_attributes=True)