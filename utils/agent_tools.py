from langchain_core.tools import tool

# Import existing Python functions
from .log_analyzer import get_pipeline_logs

from .dependency_analyzer import (
    get_upstream_dependencies,
    get_downstream_dependencies
)

from .metadata_inspector import (
    get_table_metadata,
    get_schema_history
)


@tool
def inspect_pipeline_logs(pipeline_name: str) -> list:
    """
    Retrieve execution logs for a given data pipeline.

    Use this tool when investigating pipeline execution status,
    failures, error messages, or execution history.

    It provides information about previous pipeline runs
    and their recorded errors.

    Args:
        pipeline_name: Name of the pipeline to investigate.
    """
    return get_pipeline_logs(pipeline_name)


@tool
def inspect_upstream_dependencies(pipeline_name: str) -> list:
    """
    Retrieve the direct upstream dependencies of a data pipeline.

    Use this tool when identifying which pipelines or upstream
    data sources a pipeline depends on.

    It helps investigate whether a pipeline failure could be
    related to an upstream dependency.

    Args:
        pipeline_name: Name of the pipeline to investigate.
    """
    return get_upstream_dependencies(pipeline_name)


@tool
def inspect_downstream_dependencies(pipeline_name: str) -> list:
    """
    Retrieve the direct downstream dependencies of a data pipeline.

    Use this tool when identifying which pipelines depend on
    the specified pipeline.

    It helps determine the potential downstream impact
    of a pipeline failure.

    Args:
        pipeline_name: Name of the pipeline to investigate.
    """
    return get_downstream_dependencies(pipeline_name)


@tool
def inspect_table_metadata(table_name: str) -> dict:
    """
    Retrieve the current schema and metadata of a given table.

    Use this tool when investigating table structures,
    available columns, data types, or schema information.

    It helps verify whether expected columns exist in a table.

    Args:
        table_name: Name of the table to inspect.
    """
    return get_table_metadata(table_name)


@tool
def inspect_schema_history(table_name: str) -> list:
    """
    Retrieve the recorded schema change history of a given table.

    Use this tool when investigating whether columns were
    added, removed, or modified in previous schema versions.

    It helps identify schema changes that might be related
    to a pipeline failure.

    Args:
        table_name: Name of the table to inspect.
    """
    return get_schema_history(table_name)


# Registry: Maps tool names to their corresponding Python tool objects

tool_registry = {
    "inspect_pipeline_logs": inspect_pipeline_logs,
    "inspect_upstream_dependencies": inspect_upstream_dependencies,
    "inspect_downstream_dependencies": inspect_downstream_dependencies,
    "inspect_table_metadata": inspect_table_metadata,
    "inspect_schema_history": inspect_schema_history
}
