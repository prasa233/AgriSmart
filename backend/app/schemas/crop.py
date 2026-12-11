
from datetime import date
from pydantic import BaseModel, ConfigDict, Field


class CropCreate(BaseModel):
    crop_name: str = Field(min_length=2, max_length=100)
    season: str | None = None
    sowing_date: date | None = None
    harvest_date: date | None = None
    farm_id: int = Field(gt=0)


class CropUpdate(BaseModel):
    crop_name: str | None = Field(default=None, min_length=2, max_length=100)
    season: str | None = None
    sowing_date: date | None = None
    harvest_date: date | None = None


class CropResponse(BaseModel):
    id: int
    crop_name: str
    season: str | None
    sowing_date: date | None
    harvest_date: date | None
    farm_id: int

    model_config = ConfigDict(from_attributes=True)
