
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.crop import Crop
from app.models.farm import Farm
from app.schemas.crop import CropCreate, CropUpdate, CropResponse

router = APIRouter(
    prefix="/api/v1/crops",
    tags=["Crop Management"]
)

# CREATE CROP
@router.post(
    "/",
    response_model=CropResponse,
    status_code=status.HTTP_201_CREATED
)
def create_crop(
    crop_data: CropCreate,
    db: Session = Depends(get_db)
):
    farm = db.get(Farm, crop_data.farm_id)

    if not farm:
        raise HTTPException(
            status_code=404,
            detail="Farm not found"
        )

    if (
        crop_data.sowing_date
        and crop_data.harvest_date
        and crop_data.harvest_date < crop_data.sowing_date
    ):
        raise HTTPException(
            status_code=400,
            detail="Harvest date cannot be before sowing date"
        )

    new_crop = Crop(**crop_data.model_dump())

    db.add(new_crop)
    db.commit()
    db.refresh(new_crop)

    return new_crop

# GET ALL CROPS
@router.get("/", response_model=list[CropResponse])
def get_all_crops(db: Session = Depends(get_db)):
    return db.query(Crop).all()

# GET CROP BY ID
@router.get("/{crop_id}", response_model=CropResponse)
def get_crop(crop_id: int, db: Session = Depends(get_db)):
    crop = db.get(Crop, crop_id)

    if not crop:
        raise HTTPException(
            status_code=404,
            detail="Crop not found"
        )

    return crop

# UPDATE CROP
@router.put("/{crop_id}", response_model=CropResponse)
def update_crop(
    crop_id: int,
    crop_data: CropUpdate,
    db: Session = Depends(get_db)
):
    crop = db.get(Crop, crop_id)

    if not crop:
        raise HTTPException(
            status_code=404,
            detail="Crop not found"
        )

    updates = crop_data.model_dump(exclude_unset=True)

    new_sowing = updates.get("sowing_date", crop.sowing_date)
    new_harvest = updates.get("harvest_date", crop.harvest_date)

    if (
        new_sowing
        and new_harvest
        and new_harvest < new_sowing
    ):
        raise HTTPException(
            status_code=400,
            detail="Harvest date cannot be before sowing date"
        )

    for key, value in updates.items():
        setattr(crop, key, value)

    db.commit()
    db.refresh(crop)

    return crop

# DELETE CROP
@router.delete("/{crop_id}")
def delete_crop(crop_id: int, db: Session = Depends(get_db)):
    crop = db.get(Crop, crop_id)

    if not crop:
        raise HTTPException(
            status_code=404,
            detail="Crop not found"
        )

    db.delete(crop)
    db.commit()

    return {"message": "Crop deleted successfully"}