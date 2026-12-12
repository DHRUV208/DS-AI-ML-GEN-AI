# Q8. Reusable Annotated Types, StringConstraints, & List Element Bounds (Industry-Ready — 10 Points — Step 3)
# You are building a grading & embedding submission validator.


# Tasks:
from pydantic import BaseModel, ValidationError, StringConstraints, Field
from typing import  Annotated
# class Validator(BaseModel):
CleanName= Annotated[str, StringConstraints(strip_whitespace=True, min_length=2)]
CourseCode= Annotated[str, StringConstraints(
        strip_whitespace=True,
        to_upper=True,
        pattern=r'^[A-Za-z]{2,4}-\d{3}$'
    )]
Probability= Annotated[float, Field(ge=0.0, le=1.0, allow_inf_nan=False) ]


class EvalSubmission(BaseModel):
    student_name: CleanName
    course_code: CourseCode
    scores: list[Probability] = Field(min_length=1, max_length=5)
    embedding: list[float] = Field(min_length=3, max_length=3, repr=False)


try:
    s1 = EvalSubmission(student_name="  Dhruv Mehta   ", course_code="   ml-204    ", scores=[0.85, 0.92], embedding=[0.1, -0.4, 0.7])
    s2 = EvalSubmission(
        student_name="  ",
        scores=[0.8, 1.25]
    )
    print(s1)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(f"{err['loc']}, {err['type']}, {err['msg']}")



# Define 3 reusable Annotated custom types:
# CleanName: stripped non-empty string with min_length=2 using StringConstraints.
# CourseCode: stripped, auto-uppercased string matching 2–4 letters, a hyphen, and 3 digits (e.g., " ai-101 " → "AI-101"). (Remember the StringConstraints execution order when writing your pattern!)
# Probability: float between 0.0 and 1.0 inclusive, with allow_inf_nan=False.
# Create EvalSubmission(BaseModel) using those custom types:
# student_name: CleanName
# course_code: CourseCode
# scores: list[Probability] = Field(min_length=1, max_length=5)
# embedding: list[float] = Field(min_length=3, max_length=3, repr=False)
# Valid Check: Create a submission with student_name="  ram patil  ", course_code="  ml-204 ", scores=[0.85, 0.92], embedding=[0.1, -0.4, 0.7]. Print the object and verify course_code == "ML-204" and embedding is hidden from print().
# Negative Checks: Test via try / except ValidationError that:
# student_name="   " (whitespace-only) is rejected.
# scores=[0.8, 1.25] (element inside list > 1.0) is rejected, and print err["loc"] to show the exact failing list index.