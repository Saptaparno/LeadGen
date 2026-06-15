from pydantic import BaseModel
from typing import Optional

class Lead(BaseModel):
    lead_id: Optional[str] = None
    name : str
    phone_number : str
    address : str
    website : str
    rating : float
    location: str
    sector: str
    sub_sector: str

class LeadResponse(BaseModel):
    leads : list[Lead]

class LeadResponseBody(BaseModel):
    data: list[LeadResponse]
