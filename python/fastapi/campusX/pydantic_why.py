from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated
class Patient(BaseModel):
    # name: str = Field(max_length=50)
    name: Annotated[str, Field(max_length=50,
    title='Name of the patient', description='Give the name of the patient in less than 50 chars')]

    email: EmailStr
    linkedin_url: AnyUrl
    age: int
    # weight: float = Field(gt=0)
    weight: Annotated[float,
    Field(gt=0, strict=True)]
    # married: Optional[bool] = False
    married: Annotated[bool, Field(default=None,
    description="Is the patient married or not")]
    allergies: Optional[List[str]] = Field(max_length=5)
    contact_details: Dict[str, str]


def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print("inserted into database")


patient_info = {
    'name': 'nitish',
    'age': '30',
    'linkedin_url': 'https://www.linkedin.com/in/nitishkumar',
    'email': 'abc@gmail.com',
    # 'age': 'Thirty',
    'weight': '55.8',
    # 'married': 'false',
    # 'allergies': ['Peanuts', 'Shellfish'],
    'contact_details': {
        'phone': '1234567890',
        'email': 'abc@gmail.com'
    }
 }

patient1 = Patient(**patient_info)

insert_patient_data(patient1)
