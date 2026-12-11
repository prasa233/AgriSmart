
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.farmer import Farmer
from app.schemas.farmer import (
    FarmerCreate,
    FarmerUpdate,
    FarmerResponse
)

router = APIRouter(
    prefix="/api/v1/farmers",
    tags=["Farmer Management"]
)


# CREATE FARMER
@router.post(
    "/",
    response_model=FarmerResponse,
    status_code=status.HTTP_201_CREATED
)
def create_farmer(
    farmer_data: FarmerCreate,
    db: Session = Depends(get_db)
):
    existing_phone = db.query(Farmer).filter(
        Farmer.phone == farmer_data.phone
    ).first()

    if existing_phone:
        raise HTTPException(
            status_code=409,
            detail="Phone number already registered"
        )

    if farmer_data.email:
        existing_email = db.query(Farmer).filter(
            Farmer.email == farmer_data.email
        ).first()

        if existing_email:
            raise HTTPException(
                status_code=409,
                detail="Email already registered"
            )

    new_farmer = Farmer(**farmer_data.model_dump())

    db.add(new_farmer)
    db.commit()
    db.refresh(new_farmer)

    return new_farmer


# GET ALL FARMERS
@router.get("/", response_model=list[FarmerResponse])
def get_all_farmers(db: Session = Depends(get_db)):
    return db.query(Farmer).all()


# GET FARMER BY ID
@router.get("/{farmer_id}", response_model=FarmerResponse)
def get_farmer(
    farmer_id: int,
    db: Session = Depends(get_db)
):
    farmer = db.get(Farmer, farmer_id)

    if not farmer:
        raise HTTPException(
            status_code=404,
            detail="Farmer not found"
        )

    return farmer


# UPDATE FARMER
@router.put("/{farmer_id}", response_model=FarmerResponse)
def update_farmer(
    farmer_id: int,
    farmer_data: FarmerUpdate,
    db: Session = Depends(get_db)
):
    farmer = db.get(Farmer, farmer_id)

    if not farmer:
        raise HTTPException(
            status_code=404,
            detail="Farmer not found"
        )

    updates = farmer_data.model_dump(exclude_unset=True)

    if "phone" in updates and updates["phone"] != farmer.phone:
        duplicate = db.query(Farmer).filter(
            Farmer.phone == updates["phone"],
            Farmer.id != farmer_id
        ).first()

        if duplicate:
            raise HTTPException(
                status_code=409,
                detail="Phone number already registered"
            )

    if "email" in updates and updates["email"] != farmer.email:
        if updates["email"] is not None:
            duplicate = db.query(Farmer).filter(
                Farmer.email == updates["email"],
                Farmer.id != farmer_id
            ).first()

            if duplicate:
                raise HTTPException(
                    status_code=409,
                    detail="Email already registered"
                )

    for key, value in updates.items():
        setattr(farmer, key, value)

    db.commit()
    db.refresh(farmer)

    return farmer


# DELETE FARMER
@router.delete("/{farmer_id}")
def delete_farmer(
    farmer_id: int,
    db: Session = Depends(get_db)
):
    farmer = db.get(Farmer, farmer_id)

    if not farmer:
        raise HTTPException(
            status_code=404,
            detail="Farmer not found"
        )

    db.delete(farmer)
    db.commit()

    return {"message": "Farmer deleted successfully"}
