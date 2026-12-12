# Q4. Type-Annotated Functions, Literal, & StrEnum (Easy — 8 Points)
# Write clean Python type hints (no Pydantic yet) for the following:

# Requirements:

# Define a StrEnum named LogLevel with INFO = "info", WARNING = "warning", ERROR = "error".
from enum import StrEnum
from typing import Literal
class LogLevel(StrEnum):
    INFO="info"
    WARNING="warning"
    ERROR="error"

# Write a function format_metric(name: ..., value: ..., unit: ... = None) -> str:
def format_metric(name: str, value: int | float, unit: str | None = None) -> str:
    if unit == None:
        return f"{name} = {value}"
    elif unit == "ms":
        return f"{name} = {value}{unit}"
# name is a str
# value can be an int or float
# unit is optional (str | None = None)
# Returns "accuracy = 0.94" (when unit is None) or "latency = 120 ms" (when unit="ms").
# Write a function log_alert(message: str, priority: Literal["low", "medium", "high"], level: LogLevel = LogLevel.INFO) -> str that returns a formatted alert string.
def log_alert(message: str, priority: Literal["low", "medium", "high"], level: LogLevel = LogLevel.INFO) -> str:
    return f"message -> {message}, Literal -> {priority}, level -> {level}"
# Write a function count_labels(labels: list[str]) -> dict[str, int] that returns a frequency dictionary of each label.
def count_labels(labels: list[str])-> dict[str, int]:
    y = {}
    for x in labels:
        if x in y:
            y[x] += 1
        else:
            y[x] = 1
    return y
label_input = ["a", "b", "c", "a", "b"]
res = count_labels(label_input)
print(res)


# Runtime Proof: Demonstrate in 2 lines why plain Python type hints are passive (e.g., passing "not_a_number" or "critical" still executes without raising a runtime TypeError).

