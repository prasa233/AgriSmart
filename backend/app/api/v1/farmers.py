
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.session import get_db
from app.models.farmer import Farmer
from app.schemas.farmer import (
    FarmerCreate,
    FarmerUpdate,
    FarmerResponse
)

router = APIRouter(
    prefix="/farmers",
    tags=["Farmer Management"]
)


# CREATE - Register Farmer
@router.post("/", response_model=FarmerResponse, status_code=201)
def create_farmer(
    farmer_data: FarmerCreate,
    db: Session = Depends(get_db)
):
    farmer = Farmer(**farmer_data.model_dump())

    try:
        db.add(farmer)
        db.commit()
        db.refresh(farmer)
        return farmer
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Phone number or email already exists"
        )


# READ - Get All Farmers
@router.get("/", response_model=list[FarmerResponse])
def get_farmers(db: Session = Depends(get_db)):
    return db.query(Farmer).order_by(Farmer.id).all()


# READ - Get Farmer By ID
@router.get("/{farmer_id}", response_model=FarmerResponse)
def get_farmer(
    farmer_id: int,
    db: Session = Depends(get_db)
):
    farmer = db.query(Farmer).filter(
        Farmer.id == farmer_id
    ).first()

    if not farmer:
        raise HTTPException(
            status_code=404,
            detail="Farmer not found"
        )

    return farmer


# UPDATE - Update Farmer
@router.put("/{farmer_id}", response_model=FarmerResponse)
def update_farmer(
    farmer_id: int,
    farmer_data: FarmerUpdate,
    db: Session = Depends(get_db)
):
    farmer = db.query(Farmer).filter(
        Farmer.id == farmer_id
    ).first()

    if not farmer:
        raise HTTPException(
            status_code=404,
            detail="Farmer not found"
        )

    update_data = farmer_data.model_dump(exclude_unset=True)

    if any(update_data.get(field) is None
           for field in ("full_name", "phone")
           if field in update_data):
        raise HTTPException(
            status_code=422,
            detail="Full name and phone cannot be null"
        )

    for key, value in update_data.items():
        setattr(farmer, key, value)

    try:
        db.commit()
        db.refresh(farmer)
        return farmer
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Phone number or email already exists"
        )


# DELETE - Delete Farmer
@router.delete("/{farmer_id}")
def delete_farmer(
    farmer_id: int,
    db: Session = Depends(get_db)
):
    farmer = db.query(Farmer).filter(
        Farmer.id == farmer_id
    ).first()

    if not farmer:
        raise HTTPException(
            status_code=404,
            detail="Farmer not found"
        )

    db.delete(farmer)
    db.commit()

    return {
        "message": "Farmer deleted successfully",
        "farmer_id": farmer_id
    }
