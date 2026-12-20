import json
from pathlib import Path


def get_table_metadata(table_name: str) -> dict:
    """Return metadata for the requested table."""

    metadata_file = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "metadata"
        / "table_metadata.json"
    )

    if not metadata_file.exists():
        raise FileNotFoundError(f"Metadata file not found: {metadata_file}")

    with metadata_file.open("r", encoding="utf-8") as file:
        metadata = json.load(file)

    if table_name not in metadata["tables"]:
        raise ValueError(
    f"Metadata unavailable for table '{table_name}'. "
    "The existence of the actual table is unverified."
)

    return metadata["tables"][table_name]

def get_schema_history(table_name: str) -> list:
    """Return schema change history for the requested table."""

    metadata = get_table_metadata(table_name)

    return metadata.get("history", [])