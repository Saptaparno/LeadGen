from pydantic import BaseModel

class GetLeads(BaseModel):
    name : str
    phone_number : str
    address : str
    website : str
    rating : float

class GetLeadsPage(BaseModel):
    leads: list[GetLeads]
    total: int
    limit: int
    page: int
    total_pages: int    