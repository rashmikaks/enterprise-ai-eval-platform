from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.customer import Customer

router = APIRouter(
    prefix="/crm",
    tags=["CRM"]
)


@router.post("/customers")
def create_customer(
    name: str,
    email: str,
    db: Session = Depends(get_db)
):
    customer = Customer(
        name=name,
        email=email
    )

    db.add(customer)
    db.commit()
    db.refresh(customer)

    return customer


@router.get("/customers")
def get_customers(
    db: Session = Depends(get_db)
):
    return db.query(Customer).all()