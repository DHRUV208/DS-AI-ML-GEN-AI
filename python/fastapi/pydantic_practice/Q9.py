# Q9. Controlled Vocabularies, Dates & Timezones (Medium — 9 Points — Step 4)
# Create StudentEnrollment(BaseModel) with:

# enrollment_id: UUID
# student_name: str
# dob: PastDate
# department: Department — a StrEnum with CS = "Computer Science", AI = "Artificial Intelligence", DS = "Data Science"
# study_mode: Literal["online", "offline", "hybrid"]
# enrolled_at: AwareDatetime

from pydantic import BaseModel, ValidationError, PastDate, AwareDatetime
from enum import StrEnum
from typing import Annotated, Literal
from uuid import UUID



class Department(BaseModel):
     CS="Computer Science"
     AI="Artificial Intelligence"
     DS="Data Science"

class StudentEnrollment(BaseModel):
    enrollment_id: UUID
    student_name: str
    dob: PastDate
    department: Department
    study_mode: Literal["online", "offline", "hybrid"]
    enrolled_at: AwareDatetime

try:
    s1 = StudentEnrollment(
        enrollment_id="d15782d9-3d8f-4624-a88b-c8e836569df8",
        dob="2001-08-15",
        department="Artificial Intelligence",
        study_mode="hybrid",
        rolled_at="2026-12-05T10:30:00+05:30",
    )
    s2 = StudentEnrollment(
        enrolled_at="2026-12-05T10:30:00",
        dob="2099-01-01",
        study_mode="weekend",
        enrollment_id="d15782d9-3d8f-4624-a88b-c8e836569df8",
        department="Artificial Intelligence"
    )
    print(s1,s2)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(f"{err['loc']}, {err['type']}, {err['msg']}")
# Tasks:

# Validate a valid record using raw JSON-style strings:
# enrollment_id="d15782d9-3d8f-4624-a88b-c8e836569df8"
# dob="2001-08-15"
# department="Artificial Intelligence"
# study_mode="hybrid"
# enrolled_at="2026-12-05T10:30:00+05:30"
# Print type(enrollment_id), type(dob), and check department == "Artificial Intelligence".
# Inside try / except ValidationError, verify that all 3 fail together: future dob="2099-01-01", invalid study_mode="weekend", and naive enrolled_at="2026-12-05T10:30:00" (missing timezone).
