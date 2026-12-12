# Q6. Required vs. Nullable vs. Optional, default_factory, & model_fields_set (Medium — 9 Points — Step 2)
# Create an ML experiment tracking model ExperimentLog(BaseModel) with exact field rules:

from pydantic import BaseModel, ValidationError, Field
from uuid import UUID, uuid4
from datetime import datetime, UTC


class ExperimentLog(BaseModel):
    run_id: UUID = Field(...,default_factory=uuid4)
    created_at: datetime = Field(..., default_factory=lambda: datetime.now(UTC))
    experiment_name: str= Field(...)
    parent_run_id: str | None = Field(...)
    learning_rate: float = 0.001
    notes: str | None = None
    tags: list[str] = Field(..., default_factory = list)

# run_id: auto-generated fresh UUID for every instance (Field(default_factory=...))
# created_at: auto-generated fresh UTC datetime for every instance (Field(default_factory=...))
# experiment_name: required, non-nullable str
# parent_run_id: required key, nullable (str | None)
# learning_rate: optional, non-nullable float defaulting to 0.001
# notes: optional, nullable str | None = None
# tags: fresh empty list[str] by default (Field(default_factory=list))
# Tasks:
try:
    log1 = ExperimentLog(experiment_name="baseline_v1", parent_run_id=None)
    log2 = ExperimentLog(experiment_name="tuned_v2", parent_run_id="run-001", notes="Best run")
    log3 = ExperimentLog(experiment_name="Test", learning_rate=None)
# print(log1)
    print(log1.run_id == log2.run_id)
    print(log1.tags == log2.tags)
# print(log2)
    print(log1.model_dump())
    res = log1.model_dump_json()
    print(res)
    print(log1.model_fields_set)
    print(log2.model_fields_set)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(f"loc -> {err['loc']}, type -> {err['type']}, message -> {err['msg']}")
    

# Create two separate instances:
# log1 = ExperimentLog(experiment_name="baseline_v1", parent_run_id=None)
# log2 = ExperimentLog(experiment_name="tuned_v2", parent_run_id="run-001", notes="Best run")
# Assert/prove log1.run_id != log2.run_id and log1.tags is not log2.tags.
# Print log1.model_fields_set and log2.model_fields_set — notice which fields appear and which defaults do not.
# Test inside try / except ValidationError: omitting parent_run_id completely fails, and passing learning_rate=None fails.
