from pydantic import BaseModel

class Lead(BaseModel):
    name : str
    phone_number : str
    address : str
    website : str
    rating : float

class LeadResponse(BaseModel):
    leads : list[Lead]
