from pydantic import BaseModel, ValidationError

class Student(BaseModel):
    name: str
    age: int
    course: str | None = None

model_valid = {
    "name": "Dhruv Mehta",
    "age": 25,
    "course": "Gen AI"
}

model_valid_2 = {
    "name": "Dhruv Mehta",
    "age": 25
}

model_invalid = {
    "name": "Dhruv Mehta"
}
try:
    s1 = Student(**model_valid)
    s2 = Student(**model_valid_2)
    s3 = Student(**model_invalid)
    print(s1)
    print(s2)
    print(s3)

except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(f"loc -> {err['loc']}, type -> {err['type']}, msg -> {err['msg']}")
