
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from app.core.dependencies import get_current_farmer
from app.database.session import get_db
from app.models.farmer import Farmer
from app.models.farm import Farm

router = APIRouter(
    prefix="/api/v1",
    tags=["Farmer Dashboard"]
)



@router.get("/farmers/me/dashboard")
def get_my_dashboard(
    current_farmer: Farmer = Depends(get_current_farmer),
    db: Session = Depends(get_db)
):
    

    farmer = (
        db.query(Farmer)
        .options(
            joinedload(Farmer.farms)
            .joinedload(Farm.crops)
        )
        .filter(Farmer.id == farmer_id)
        .first()
    )

    if not farmer:
        raise HTTPException(
            status_code=404,
            detail="Farmer not found"
        )

    farms_data = []
    all_crops = []

    for farm in farmer.farms:
        farm_crops = []

        for crop in farm.crops:
            crop_data = {
                "id": crop.id,
                "crop_name": crop.crop_name,
                "season": crop.season,
                "sowing_date": (
                    crop.sowing_date.isoformat()
                    if crop.sowing_date else None
                ),
                "harvest_date": (
                    crop.harvest_date.isoformat()
                    if crop.harvest_date else None
                )
            }

            farm_crops.append(crop_data)
            all_crops.append(crop_data)

        farms_data.append({
            "id": farm.id,
            "farm_name": farm.farm_name,
            "location": farm.location,
            "area_acres": farm.area_acres,
            "crops": farm_crops
        })

    return {
        "farmer": {
            "id": farmer.id,
            "full_name": farmer.full_name,
            "phone": farmer.phone,
            "email": farmer.email
        },
        "total_farms": len(farms_data),
        "total_crops": len(all_crops),
        "farms": farms_data,
        "crops": all_crops
    }
