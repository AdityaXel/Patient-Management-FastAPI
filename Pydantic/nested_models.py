from pydantic import BaseModel

class Address(BaseModel):
    city : str
    state: str
    pin: str 

class Patient(BaseModel):
    name : str
    gender: str
    age: int 
    address : Address
    
address_dict = {"city":"Gurgaon", "state":"Haryana","pin": "301019"}

address1 = Address(**address_dict)

patient_dict = {"name":"Aditya","gender":"M", "age":22,"address": address1}

Patient1 = Patient(**patient_dict)

#print(Patient1)

temp = Patient1.model_dump_json(exclude_unset=True) # 
#temp = Patient1.model_dump_json(exclude=["name","gender"])
print(temp)
print(type(temp))
