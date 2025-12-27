# Step 1 Creating Class  
# Pydantic is used for Type validation and Data Validation.
from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: Annotated[str, Field(max_length=50, title = " Name of the Patient", description='Give the name of patient in less than 50 chars', examples=['Nitish','Nitesh','Aditya'])]
    email : EmailStr
    age: int
    weight: float 
    married: bool
    allergies: List[str] 
    contact_details: Dict[str, str]
    
    @field_validator("email", mode='after') # By default mode is after  
    @classmethod
    def email_validator(cls,value):
        valid_domain = ['hdfc.com','icici.com']
        
        domain_name = value.split('@')[-1]
        if domain_name not in valid_domain:
            raise ValueError('Not a valid domain')
        return value 
    
    @field_validator('name')
    @classmethod
    def transform_name(cls,value):
        return value.upper()
    
    @field_validator('age', mode = 'after')
    @classmethod
    def validate_age(cls, value):
        if 0<value<100:
            return value
        else:
            raise ValueError("Age should be in between 0 and 100")
            
        
    
Patient_info = {"name":"Aditya","email":"adityapec2023@hdfc.com" ,"age":"30","weight": 75.2, "married":True, "allergies":["pollen","dust"], "contact_details":{"email":"aditya121@gmail.com", "Phone no": "6375393661"}}
Patient1 = Patient(**Patient_info)  # -- Here validation -- and type coercion is there 

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('inserted')
    
insert_patient_data(Patient1)