from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
# from typing import List, Dict

class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    # allergies: List[str]
    allergies:list[str] 
    contact_details: dict[str, str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', "icici.com"]
        domain_name = value.split('@')[1]
        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        print("cls: ", cls)
        print("value: ", value)
        return value.upper()

    @field_validator('age'
    , mode='after'
    )
    @classmethod
    def validate_age(cls, value):
        if 0<value< 100:
            return value
        else:
          raise ValueError("Age should be in between 0 & 100")
          


patient_info = {
    'name': 'nitish',
    'email': 'abc@hdfc.com',
    'age': '30',
    'weight': "70.5",
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {
        'phone': '1234567890'
        
    }

}
def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print("inserted into database")


patient1 = Patient(**patient_info)

insert_patient_data(patient1)

from pydantic import BaseModel, field_validator, model_validator, computed_field

class User(BaseModel):
    username: str

