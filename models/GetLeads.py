from pydantic import BaseModel

class GetLeads(BaseModel):
    name : str
    phone_number : str
    address : str
    website : str
    rating : float