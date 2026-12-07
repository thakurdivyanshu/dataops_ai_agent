import json
from pathlib import Path

dependency_file = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "metadata"
    / "pipeline_dependencies.json"
)

if not dependency_file.exists(): 
    raise FileNotFoundError(f"dependency file not found - {dependency_file}")

with dependency_file.open("r",encoding="utf-8") as file:
    dependency_json=json.load(file)



def get_upstream_dependencies(pipeline_name: str) -> list:
    """Return the direct upstream dependencies of a pipeline.""" 
    if pipeline_name not in dependency_json:
        raise ValueError(f"Pipeline '{pipeline_name}' does not exist")
    return dependency_json[pipeline_name]



def get_downstream_dependencies(pipeline_name: str) -> list:
    """Return the direct downstream dependencies of a pipeline."""
    if pipeline_name not in dependency_json:
        raise ValueError(f"Pipeline '{pipeline_name}' does not exist")
    upstream_dependency = []
    for key,val in dependency_json.items():
        if pipeline_name in val:
            upstream_dependency.append(key)
    return upstream_dependency