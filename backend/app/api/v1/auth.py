
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.farmer import Farmer
from app.schemas.auth import (
    FarmerRegister,
    FarmerLogin,
    FarmerPublic,
    TokenResponse
)
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)

router = APIRouter(
    prefix="/api/v1/auth",
    tags=["Authentication"]
)


# Farmer Registration
@router.post(
    "/register",
    response_model=FarmerPublic,
    status_code=status.HTTP_201_CREATED
)
def register_farmer(
    data: FarmerRegister,
    db: Session = Depends(get_db)
):
    existing_phone = db.query(Farmer).filter(
        Farmer.phone == data.phone
    ).first()

    if existing_phone:
        raise HTTPException(
            status_code=409,
            detail="Phone number already registered"
        )

    if data.email:
        existing_email = db.query(Farmer).filter(
            Farmer.email == data.email
        ).first()

        if existing_email:
            raise HTTPException(
                status_code=409,
                detail="Email already registered"
            )

    farmer = Farmer(
        full_name=data.full_name,
        phone=data.phone,
        email=data.email,
        password_hash=hash_password(data.password)
    )

    try:
        db.add(farmer)
        db.commit()
        db.refresh(farmer)
    except Exception:
        db.rollback()
        raise

    return farmer


# Farmer Login
@router.post("/login", response_model=TokenResponse)
def login_farmer(
    data: FarmerLogin,
    db: Session = Depends(get_db)
):
    farmer = db.query(Farmer).filter(
        Farmer.phone == data.phone
    ).first()

    if (
        not farmer
        or not farmer.password_hash
        or not verify_password(data.password, farmer.password_hash)
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid phone number or password"
        )

    token = create_access_token(farmer.id)

    return {
        "access_token": token,
        "token_type": "bearer",
        "farmer": farmer
    }
