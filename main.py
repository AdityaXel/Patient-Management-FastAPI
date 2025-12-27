from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse 
from pydantic import BaseModel, Field, computed_field 
from typing import Annotated, Literal, Optional

import json 

app = FastAPI()

class Patient(BaseModel):
    id : Annotated[str, Field(..., description="ID of the patient", examples=['P001'])]
    name: Annotated[str, Field(..., description="Name of the Patient")]
    city :Annotated[str, Field(..., description="city where patient is living")]
    age : Annotated[int, Field(..., description="Enter the age of patient")]
    gender : Annotated[Literal['Male','Female','Others'], Field(..., description="Gender of the patient")]
    height : Annotated[float, Field(..., description="Height of the patient in mtrs")]
    weight : Annotated[float, Field(..., description="Weight of the patient in Kgs")]
    
    @computed_field
    @property
    def bmi(self) -> float :
        bmi = round(self.weight/(self.height)**2,2) 
        return bmi 
    
    @computed_field
    @property
    def verdict(self) -> str :
        if self.bmi < 18.5:
            return "UnderWeight"
        elif self.bmi < 30:
            return "Normal"
        else:
            return "Overweight"
        
class PatientUpdate(BaseModel):
    id : Annotated[Optional[str], Field(default=None)]
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None)]
    gender: Annotated[Optional[Literal['Male','Female','Others']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]
    

def load_data():
    with open("patients.json","r") as f : 
        data = json.load(f)
    return data 

def save_data(data):
    with open("patients.json",'w') as f :
        json.dump(data, f)
    return data 
     

@app.get("/")
def hello():
    return{"message":"Patient Management System API "} 

@app.get('/about')
def about() : 
    return{"about":"A fully functional API System to manage your Patient record"}
      
@app.get("/view")
def view():
    data = load_data()
    return data 

@app.get("/patient/{patient_id}")
def view_patient(patient_id: str = Path(..., description="Enter the Patient ID here", example='P001')):
    # Load all the data 
    data = load_data()
    if patient_id in data :
        return data[patient_id]
    raise HTTPException(status_code=404, detail="Patient_id not found ")

@app.get('/Sort') 
def sort_patients(sort_by: str = Query(..., description="Sort on basis ofheight,weight or BMI"),order: str = Query('asc', description="Sorting in asc or desc order")) :
    
    valid_field = ['height','weight','bmi']
    if sort_by not in valid_field:
        raise HTTPException(status_code=400, detail=f'Invalid field select from{valid_field}')
    
    if order not in ['asc','desc']:
        raise HTTPException(status_code=400, detail="Invalid order select")
    
    data = load_data() 
    sort_order = True if order=="desc" else False
    
    sorted_data = sorted(data.values(), key = lambda x: x.get(sort_by,0), reverse = sort_order)
    return sorted_data
        
    
@app.post("/create")
def create_patient(patient: Patient):
    
    #load existing data 
    data = load_data()
    
    #check if patient name is already Created or Not 
    if patient.id in data :
        raise HTTPException(status_code=400, detail="Patient already exist")
    
    # New patient added to the database
    data[patient.id] = patient.model_dump(exclude=['id'])

    # Saving Data into Json File
    save_data(data)
    
    return JSONResponse(status_code=201, content={'message: Patient added Successfully'})

@app.put('/edit/{patient_id}')
def patient_update(patient_id: str, patient_update: PatientUpdate):
    data = load_data()
    
    if patient_id not in data :
        raise HTTPException(status_code=400, details='Patient id not Found')
    
    existing_patient_info  = data[patient_id]
    
    Updated_patient_id_info = patient_update.model_dump(exclude_unset=True) # Change pydantic model to Dictionaries

    for key, value in Updated_patient_id_info.items() :
        existing_patient_info[key] = value 
            
    existing_patient_info['id'] = patient_id
    patient_pydantic_obj = Patient(**existing_patient_info) 
    # for Updated Value of BMI & Verdict , then
    # existing_patient_info ---> Pydantic Object --->Updated BMI & Verdict --> Dictionaries through dump Method.
    existing_patient_info = patient_pydantic_obj.model_dump(exclude='id') 
    # add this dict to the data 
    data[patient_id] = existing_patient_info 
    
    # Save data 
    save_data(data)
    
    return JSONResponse(status_code=200, content={'message':'Patient Updated'})

@app.delete("delete/{patient_id}")
def delete_patient(patient_id: str):
    data = load_data()
    
    if patient_id not in data : 
        raise HTTPException(status_code=404, detail='Patient not Found')
    
    del data[patient_id]
    
    save_data(data)
    
    return JSONResponse(status_code=200, content={'message':'Patient Deleted Successfully '})
    
    
    
    

