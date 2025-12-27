# Step 1 Creating Class  
# Pydantic is used for Type validation and Data Validation.
from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: Annotated[str, Field(max_length=50, title = " Name of the Patient", description='Give the name of patient in less than 50 chars', examples=['Nitish','Nitesh','Aditya'])]
    #email : EmailStr
    #linked_in : AnyUrl
    age: int = Field(gt= 0, lt=120)
    weight: Annotated[float,Field(gt = 0, strict=True)]
    married: bool = False #  we can assign by default values .
    allergies: Annotated[Optional[List[str]] ,Field(default=None,max_length=5)]  # Here Optional Parameters is there .
    contact_details: Dict[str, str]
    
Patient_info = {"name":"Aditya", "age":"30","weight": 75.2, "married":True, "allergies":["pollen","dust"], "contact_details":{"email":"aditya121@gmail.com", "Phone no": "6375393661"}}
Patient1 = Patient(**Patient_info)

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.contact_details)
    print('inserted')
    
insert_patient_data(Patient1)