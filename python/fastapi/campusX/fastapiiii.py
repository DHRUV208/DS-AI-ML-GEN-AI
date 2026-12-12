from fastapi import FastAPI, Path, HTTPException, Query
from pydantic import BaseModel, ValidationError, Field, computed_field
import json
import pathlib
from typing import Annotated, Literal

app = FastAPI()

BASE_DIR = pathlib.Path(__file__).resolve().parent

class Patient(BaseModel):
    id: Annotated[str, Field(..., description="ID of patient", example="P001")]
    name: Annotated[str, Field(...,description="Name of patient")]
    city: Annotated[str, Field(..., description="city of patient")]
    age: Annotated[int, Field(..., gt=0, lt=100, description="age of patient should be between 0 & 100")]
    gender: Annotated[Literal["male", "female", "others"], Field(...,description="gender of patient")]
    height: Annotated[float, Field(...,description="height of patient in meters")]
    weight: Annotated[float, Field(...,description="weight of patient in kgs")]

    @computed_field
    @property
    def bmi(self):
        bmi = round(self.weight/ (self.height ** 2), 2)
        return bmi

    @computed_field
    @property
    def verdict(self):
        if(self.bmi<18.5):
            return "Underweight"
        elif (self.bmi<25):
            return "Normal/Healthy Weight"
        elif (self.bmi<30):
            return "Overweight"
        else:
            return "Obese"

def load_data():
    file_path = BASE_DIR / 'patients.json'
    with open(file_path, 'r') as f:
        data = json.load(f)

    return data


