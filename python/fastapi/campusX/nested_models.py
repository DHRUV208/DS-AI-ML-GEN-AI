from pydantic import BaseModel, EmailStr, model_validator, field_validator, computed_field

class Address(BaseModel):
    city: str
    state: str
    pin: str


class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    height: float
    address: Address
    married: bool
    allergies: list[str]
    contact_details: dict[str, str]


    @computed_field
    @property
    def calculate_bmi(self) -> float:
        bmi = round(self.weight/self.height**2, 2)
        return bmi

    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError("Patients older than 60 must have an emergency contact")
        return model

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
          
address_dict = {
    "city": "G-Town",
    "state": "Haryana",
    "pin": "122017"
}

address1 = Address(**address_dict)


patient_info = {
    'name': 'nitish',
    'email': 'abc@icici.com',
    'age': '65',
    "weight": 75.9,
    "address": address1,
    "married": True,
    "height": 1.9,
    "allergies": ['pollen','dust'],
    'contact_details': {
        "phone": "876543",
        "emergency": "987"
    }

}

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print("BMI: ", patient.calculate_bmi)
    print(patient.address)
    print("inserted into database")


patient1 = Patient(**patient_info)

insert_patient_data(patient1)
