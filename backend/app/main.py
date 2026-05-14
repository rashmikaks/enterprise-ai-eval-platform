from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.database import Base, engine

# Models
from app.models.customer import Customer
from app.models.ticket import Ticket
from app.models.inventory import Inventory
from app.models.agent_run import AgentRun
from app.models.evaluation import Evaluation
from app.models.tool_trace import ToolTrace

# Routers
from app.api.crm import router as crm_router
from app.api.tickets import router as ticket_router
from app.api.inventory import router as inventory_router
from app.api.workflows import router as workflow_router
from app.api.agent import router as agent_router

# Create database tables
Base.metadata.create_all(bind=engine)

# FastAPI app
app = FastAPI(
    title="Enterprise AI Evaluation Platform"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(crm_router)
app.include_router(ticket_router)
app.include_router(inventory_router)
app.include_router(workflow_router)
app.include_router(agent_router)

@app.get("/")
def root():
    return {
        "message": "Enterprise AI Evaluation Platform Running"
    }