from sqlalchemy.orm import Session

from app.models.customer import Customer
from app.models.ticket import Ticket
from app.models.inventory import Inventory

from app.services.tool_logger import ToolLogger


class EnterpriseAgent:

    def __init__(self):

        self.tool_logger = ToolLogger()

    def process_task(
        self,
        task: str,
        db: Session
    ):

        task = task.lower()

        if "refund" in task:

            customer = db.query(Customer).first()

            self.tool_logger.log_tool_call(
                db=db,
                tool_name="CRM Lookup",
                tool_input="Fetch first customer",
                tool_output=str(customer.name if customer else None),
                execution_status="success"
            )

            ticket = db.query(Ticket).first()

            self.tool_logger.log_tool_call(
                db=db,
                tool_name="Ticket Lookup",
                tool_input="Fetch first ticket",
                tool_output=str(ticket.issue_type if ticket else None),
                execution_status="success"
            )

            inventory = db.query(Inventory).first()

            self.tool_logger.log_tool_call(
                db=db,
                tool_name="Inventory Lookup",
                tool_input="Fetch first inventory item",
                tool_output=str(
                    inventory.product_name if inventory else None
                ),
                execution_status="success"
            )

            if not customer:
                return {
                    "status": "failed",
                    "reason": "No customer found"
                }

            if not ticket:
                return {
                    "status": "failed",
                    "reason": "No ticket found"
                }

            if not inventory:
                return {
                    "status": "failed",
                    "reason": "No inventory found"
                }

            if inventory.stock <= 0:
                return {
                    "status": "rejected",
                    "reason": "Inventory unavailable"
                }

            ticket.status = "resolved"

            db.commit()

            return {
                "status": "approved",
                "workflow": "refund",
                "customer": customer.name,
                "inventory_item": inventory.product_name
            }

        return {
            "status": "unknown_task"
        }