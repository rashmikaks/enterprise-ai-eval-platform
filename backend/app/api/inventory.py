from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.inventory import Inventory

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"]
)


@router.post("/")
def create_inventory_item(
    product_name: str,
    stock: int,
    warehouse_location: str,
    db: Session = Depends(get_db)
):
    item = Inventory(
        product_name=product_name,
        stock=stock,
        warehouse_location=warehouse_location
    )

    db.add(item)
    db.commit()
    db.refresh(item)

    return item


@router.get("/")
def get_inventory(
    db: Session = Depends(get_db)
):
    return db.query(Inventory).all()