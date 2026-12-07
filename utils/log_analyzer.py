import json
from pathlib import Path


def get_pipeline_logs(pipeline_name: str) -> list:
    """Load execution records for the requested pipeline from data/logs."""
    logs_directory = Path(__file__).resolve().parent.parent / "data"/"logs"
    log_file = logs_directory / f"{pipeline_name}.json"

    if not log_file.exists():
        raise FileNotFoundError(f"Pipeline log file not found: {log_file}")

    with log_file.open("r", encoding="utf-8") as file:
        executions = json.load(file)

    return [
        execution
        for execution in executions
        if execution.get("pipeline_name") == pipeline_name
    ]

 