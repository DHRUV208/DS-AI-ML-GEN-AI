from pydantic import BaseModel
class Address(BaseModel):
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address: Address 

address_dict = {
    "city": "Gurgaon",
    "state": "Haryana",
    "pin": "122017"
}

address1 = Address(**address_dict)

patient_dict = {
    "name": "Dhruv",
    "gender": "Male",
    "age": 22,
    "address": address_dict
}

patient = Patient(**patient_dict)
print(patient)
temp = patient.model_dump(include=['name'])
print(temp)
print(type(temp))


# Merge dictionaries and add common values*

# Given:

d1 = {"apple": 10, "banana": 20, "orange": 15}
d2 = {"banana": 30, "orange": 25, "grapes": 40}

# Merge both dictionaries.

# If a key exists in both dictionaries, add their values.


from pydantic import BaseModel, ValidationError

class Students(BaseModel):
    