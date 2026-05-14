from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.customer import Customer
from app.models.ticket import Ticket
from app.models.inventory import Inventory

router = APIRouter(
    prefix="/workflows",
    tags=["Workflows"]
)


@router.post("/refund")
def process_refund(
    customer_id: int,
    ticket_id: int,
    inventory_id: int,
    db: Session = Depends(get_db)
):

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    inventory = db.query(Inventory).filter(
        Inventory.id == inventory_id
    ).first()

    if not customer:
        return {"error": "Customer not found"}

    if not ticket:
        return {"error": "Ticket not found"}

    if not inventory:
        return {"error": "Inventory item not found"}

    if inventory.stock <= 0:
        return {
            "refund_status": "rejected",
            "reason": "Out of stock"
        }

    ticket.status = "resolved"

    db.commit()

    return {
        "refund_status": "approved",
        "customer": customer.name,
        "ticket_issue": ticket.issue_type,
        "inventory_item": inventory.product_name
    }