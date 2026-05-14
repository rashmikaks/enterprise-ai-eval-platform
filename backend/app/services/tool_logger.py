from app.models.tool_trace import ToolTrace


class ToolLogger:

    def log_tool_call(
        self,
        db,
        tool_name: str,
        tool_input: str,
        tool_output: str,
        execution_status: str
    ):

        trace = ToolTrace(
            tool_name=tool_name,
            tool_input=tool_input,
            tool_output=tool_output,
            execution_status=execution_status
        )

        db.add(trace)

        db.commit()

        db.refresh(trace)

        return trace