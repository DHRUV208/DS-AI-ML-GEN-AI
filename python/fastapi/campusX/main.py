from fastapi import FastAPI, Path, HTTPException, Query
import json
import pathlib

app = FastAPI()

BASE_DIR = pathlib.Path(__file__).resolve().parent

@app.get('/')
def hello():
    return {
        'message': "Patient management system api"
    }

@app.get('/about')
def about():
    return {
        'message': "fully functional api to manage your patient records"
    }

def load_data():
    file_path = BASE_DIR / 'patients.json'
    with open(file_path, 'r') as f:
        data = json.load(f)

    return data

@app.get('/view')
def view():
    data = load_data()

    return data


@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(..., description="ID of the patient in the DB", example="P001")):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    else:
        raise HTTPException(
            status_code=404,
            detail='Patient not found'
        )
        # return {'error':'Patient not found'}
    

@app.get("/sort")
def sort_patients(sort_by: str = Query(..., description="Sort on the basis of height, weight or bmi"), order: str = Query('asc', description="sort in asc or desc order")):
    valid_fields = ['height', 'weight', 'bmi']
    if sort_by not in valid_fields:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid field, select from {valid_fields}"

            )
    if order not in ['asc', 'desc']:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid order select between asc & desc"
        )
    data = load_data()
    sort_order = True if order == 'desc' else False
    sorted_data = sorted(
        data.values(), 
        key= lambda x: x.get(sort_by, 0), reverse=sort_order    
    )
    return sorted_data