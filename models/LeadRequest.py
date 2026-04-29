from pydantic import BaseModel

class LeadRequest(BaseModel):
    name: str
    location: str
    sector: str
    sub_sector: str
    rating: float