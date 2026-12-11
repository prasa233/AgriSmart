
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.farm import Farm
from app.models.farmer import Farmer
from app.schemas.farm import FarmCreate, FarmUpdate, FarmResponse

router = APIRouter(
    prefix="/api/v1/farms",
    tags=["Farm Management"]
)

# CREATE FARM
@router.post(
    "/",
    response_model=FarmResponse,
    status_code=status.HTTP_201_CREATED
)
def create_farm(
    farm_data: FarmCreate,
    db: Session = Depends(get_db)
):
    farmer = db.get(Farmer, farm_data.farmer_id)

    if not farmer:
        raise HTTPException(
            status_code=404,
            detail="Farmer not found"
        )

    new_farm = Farm(**farm_data.model_dump())

    db.add(new_farm)
    db.commit()
    db.refresh(new_farm)

    return new_farm

# GET ALL FARMS
@router.get("/", response_model=list[FarmResponse])
def get_all_farms(db: Session = Depends(get_db)):
    return db.query(Farm).all()

# GET FARM BY ID
@router.get("/{farm_id}", response_model=FarmResponse)
def get_farm(farm_id: int, db: Session = Depends(get_db)):
    farm = db.get(Farm, farm_id)

    if not farm:
        raise HTTPException(
            status_code=404,
            detail="Farm not found"
        )

    return farm

# UPDATE FARM
@router.put("/{farm_id}", response_model=FarmResponse)
def update_farm(
    farm_id: int,
    farm_data: FarmUpdate,
    db: Session = Depends(get_db)
):
    farm = db.get(Farm, farm_id)

    if not farm:
        raise HTTPException(
            status_code=404,
            detail="Farm not found"
        )

    updates = farm_data.model_dump(exclude_unset=True)

    for key, value in updates.items():
        setattr(farm, key, value)

    db.commit()
    db.refresh(farm)

    return farm

# DELETE FARM
@router.delete("/{farm_id}")
def delete_farm(farm_id: int, db: Session = Depends(get_db)):
    farm = db.get(Farm, farm_id)

    if not farm:
        raise HTTPException(
            status_code=404,
            detail="Farm not found"
        )

    db.delete(farm)
    db.commit()

    return {"message": "Farm deleted successfully"}