from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.ticket import Ticket

router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"]
)


@router.post("/")
def create_ticket(
    customer_id: int,
    issue_type: str,
    description: str,
    db: Session = Depends(get_db)
):
    ticket = Ticket(
        customer_id=customer_id,
        issue_type=issue_type,
        description=description
    )

    db.add(ticket)
    db.commit()
    db.refresh(ticket)

    return ticket


@router.get("/")
def get_tickets(
    db: Session = Depends(get_db)
):
    return db.query(Ticket).all()