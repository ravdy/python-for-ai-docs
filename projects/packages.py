import yaml
from typing import Literal
from pydantic import BaseModel, ValidationError

config = yaml.safe_load("service:\n  name: api\n  port: 443")
print(config["service"]["port"])


class Incident(BaseModel):
    severity: Literal["High", "Low"]
    evidence: list[str]


for raw in ['{"severity":"High","evidence":["timeout"]}', '{"severity":"Maybe"}']:
    try:
        print(Incident.model_validate_json(raw).model_dump())
    except ValidationError as error:
        print("Review required:", error.error_count(), "validation errors")
