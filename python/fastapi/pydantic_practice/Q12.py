# Q12. TypeAdapter on Raw JSON Arrays & In-Memory Python Lists (Industry-Ready — 9 Points — Step 5)
# You are given this raw JSON array string representing 3 student records:

raw_students_json = """
[
    {
        "id": "d15782d9-3d8f-4624-a88b-c8e836569df8",
        "name": "Eric Travis",
        "date_of_birth": "1995-05-25",
        "GPA": "3.0",
        "course": "Computer Science",
        "fees_paid": false
    },
    {
        "id": "4c7b4c43-c863-4855-abc0-3657c078ce23",
        "name": "Mark Smith",
        "date_of_birth": "1996-02-10",
        "GPA": "2.5",
        "course": null,
        "fees_paid": true
    },
    {
        "id": "5cd9ad59-fcf1-462c-8863-282a9fb693e4",
        "name": "Marissa Barker",
        "date_of_birth": "1996-10-01",
        "GPA": "3.5",
        "course": "Biology",
        "fees_paid": false
    }
]
"""

python_students = [
    {
        "id": "d15782d9-3d8f-4624-a88b-c8e836569df8",
        "name": "Aarav Sharma",
        "date_of_birth": "1998-04-15",
        "GPA": 3.6,
        "course": "AI",
        "fees_paid": True,
    },
    {
        "id": "4c7b4c43-c863-4855-abc0-3657c078ce23",
        "name": "Riya Verma",
        "date_of_birth": "1999-08-20",
        "GPA": 4.8,  # Invalid: > 4.0
        "course": None,
        "fees_paid": False,
    },
]
# Tasks:
from pydantic import BaseModel, ValidationError, Field, TypeAdapter
from uuid import UUID
from datetime import date
class StudentRecord(BaseModel):
    id: UUID
    name: str
    date_of_birth: date
    GPA: float = Field(ge=0.0, le=4.0 )
    course: str | None = None
    fees_paid: bool


# Create a StudentRecord(BaseModel) matching all 6 fields (id: UUID, name: str, date_of_birth: date, GPA: float with ge=0.0, le=4.0, course: str | None = None, fees_paid: bool).
try:

    student_adapter = TypeAdapter(list[StudentRecord])
    print(student_adapter)
    print("-"*50)
    students = student_adapter.validate_json(raw_students_json)
    print(type(students))
    # Verify len(students) == 3 and print each student's name and GPA

    print(len(students))
    print("-"*50)
    for s in students:
        print(s.name)
        print(type(s))
        print(f"{s.name}, {s.GPA}")

        
        
        if s.course == None:
            print("*"*50)
            print(f"{s.name}")
        res = s.model_dump(mode="json", exclude_none=True)
        print("-"*50)
        print("res -> ", res)



# Export the entire students list back into a formatted JSON string using adapter.dump_json(students, indent=2).decode().
    res_student = student_adapter.dump_json(
        students, indent=2
    ).decode()
    print("-"*50)
    print(res_student)
    # Export "Mark Smith" (whose course is None) using model_dump(mode="json", exclude_none=True) and verify "course" is removed from the dictionary.


    # In-Memory Python List Check: Pass a Python list[dict] (not a JSON string!) with 1 valid student and 1 invalid student (GPA=4.8) to adapter.validate_python(...) inside try / except ValidationError as e: and print the exact failing err["loc"] index.
    res7 = student_adapter.validate_python(python_students)





except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(f"{err['loc']}, {err['type']}, {err['msg']}")
    


# Create adapter = TypeAdapter(list[StudentRecord]) once, and parse raw_students_json using adapter.validate_json(raw_students_json).
# .
# Export "Mark Smith" (whose course is None) using model_dump(mode="json", exclude_none=True) and verify "course" is removed from the dictionary.
# Export the entire students list back into a formatted JSON string using adapter.dump_json(students, indent=2).decode().
# In-Memory Python List Check: Pass a Python list[dict] (not a JSON string!) with 1 valid student and 1 invalid student (GPA=4.8) to adapter.validate_python(...) inside try / except ValidationError as e: and print the exact failing err["loc"] index.
