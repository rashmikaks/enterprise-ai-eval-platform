import time

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.agents.orchestrator import EnterpriseAgent

from app.evaluation.evaluator import WorkflowEvaluator

from app.services.logger import AgentLogger

router = APIRouter(
    prefix="/agent",
    tags=["AI Agent"]
)

agent = EnterpriseAgent()

evaluator = WorkflowEvaluator()

logger = AgentLogger()


@router.post("/execute")
def execute_task(
    task: str,
    db: Session = Depends(get_db)
):

    start_time = time.time()

    workflow_result = agent.process_task(
        task=task,
        db=db
    )

    execution_time = time.time() - start_time

    evaluation = evaluator.evaluate(
        workflow_result=workflow_result,
        execution_time=execution_time
    )

    log_result = logger.log_run(
        db=db,
        task=task,
        workflow_result=workflow_result,
        evaluation_result=evaluation,
        execution_time=execution_time
    )

    return {
        "workflow_result": workflow_result,
        "evaluation": evaluation,
        "logging": log_result
    }