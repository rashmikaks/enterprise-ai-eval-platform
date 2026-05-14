from app.models.agent_run import AgentRun
from app.models.evaluation import Evaluation


class AgentLogger:

    def log_run(
        self,
        db,
        task: str,
        workflow_result: dict,
        evaluation_result: dict,
        execution_time: float
    ):

        agent_run = AgentRun(
            task_id=1,
            model_name="enterprise-agent-v1",
            status=workflow_result.get("status"),
            latency=execution_time,
            token_usage=0
        )

        db.add(agent_run)
        db.commit()
        db.refresh(agent_run)

        evaluation = Evaluation(
            agent_run_id=agent_run.id,
            accuracy_score=evaluation_result.get("overall_score"),
            hallucination_score=evaluation_result.get("hallucination_risk"),
            tool_usage_score=evaluation_result.get("tool_usage_score"),
            comments="Auto-evaluated workflow"
        )

        db.add(evaluation)
        db.commit()

        return {
            "agent_run_id": agent_run.id
        }