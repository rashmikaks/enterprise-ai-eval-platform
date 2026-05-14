import time


class WorkflowEvaluator:

    def evaluate(
        self,
        workflow_result: dict,
        execution_time: float
    ):

        success = 1 if workflow_result.get("status") == "approved" else 0

        tool_usage_score = 0.9

        hallucination_risk = 0.1

        latency_score = max(
            0,
            1 - execution_time
        )

        overall_score = (
            success * 0.4 +
            tool_usage_score * 0.3 +
            latency_score * 0.2 +
            (1 - hallucination_risk) * 0.1
        )

        return {
            "task_success": success,
            "tool_usage_score": tool_usage_score,
            "hallucination_risk": hallucination_risk,
            "latency_score": latency_score,
            "overall_score": round(overall_score, 2)
        }
    