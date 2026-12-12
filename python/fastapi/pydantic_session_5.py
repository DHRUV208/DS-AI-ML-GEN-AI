from datetime import date


from pydantic import BaseModel

class UserProfile(BaseModel):
    username: str
    email: str
    role: str = "Student"
    bio: str | None = None
    phone: str | None = None


u = UserProfile(
    username = "Ram",
    email = "dhruv@gmail.com",
    
    )

print(u)

print(u.model_dump())
print(u.model_dump(include={"username", "role"}))
print(u.model_dump(exclude={"email"}))


from datetime import date
from pydantic import BaseModel, TypeAdapter
from uuid import UUID
from fastapi import Path

import pathlib

BASE_DIR = pathlib.Path(__file__).resolve().parent


class StudentRecord(BaseModel):
    id: UUID
    name: str
    date_of_birth: date
    GPA: float
    course: str | None = None
    department: str
    fees_paid: bool


r_json = BASE_DIR / 'campusX/patients.json'

content = r_json.read_text(encoding="utf-8")

# # print(content)

# #  adaptor creation

# student_adapter = TypeAdapter(dict[str, StudentRecord])
# students = student_adapter.validate_json(content)
# print(students)

from typing import Literal
class PatientRecord(BaseModel):
    name: str
    city: str
    age: int
    gender: Literal["male", "female", "others"]
    height: float
    weight: float
    bmi: float
    verdict: str

patient_adapter = TypeAdapter(dict[str, PatientRecord])
patients = patient_adapter.validate_json(content)

print(patients)

from pydantic import BaseModel

class Address(BaseModel):
    city: str
    pincode: str

class Student(BaseModel):
    name: str
    address: Address

s = Student(
    name="Dhruv",
            address={
                "city": "Pune",
                "pincode": "411012"
            }
            )
print(s)


class OrderItem(BaseModel):
    name: str
    price: float
    internal_cost: float

class Order(BaseModel):
    customer: str
    items: list[OrderItem]

o = Order(
    customer="Dhruv",
    items = [
        {
            "name": "Book",
            "price": 500,
            "internal_cost": 200
        },
        {
            "name": "Pen",
            "price": 100,
            "internal_cost": 50
        }
    ]
)

print(o)
print(o.model_dump())
print(o.model_dump(exclude={"items": {"__all__":{"internal_cost"}}}))
