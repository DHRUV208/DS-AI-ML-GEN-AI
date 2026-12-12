from pydantic import BaseModel, ValidationError

class Employee(BaseModel):
    name: str
    age: int
    salary: float
    is_active: bool

model_valid = {
    "name": "Dhruv",
    "age":24,
    "salary": 55000.50,
    "is_active": True
}


model_invalid = {
    "name": 23,
    "age" : "Twenty",
    "salary": "fifty thousand",
    "is_active": "twenty"
}
try:
    e1 = Employee(**model_valid)
    e2 = Employee(**model_invalid)
    print(e1)
    print(e2)
    print(f"name={e1.name!r} age={e1.age} salary={e1.salary:.2f} is_active={e1.is_active}")
except ValidationError as e:
    print(e.error_count())
    for er in e.errors():
        print(f"loc -> {er['loc']}, type -> {er['type']}, message -> {er['msg']}")
        
