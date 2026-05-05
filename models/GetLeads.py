from pydantic import BaseModel
from typing import Optional

class GetLeads(BaseModel):
    lead_id: Optional[str] = None
    name : str
    phone_number : str
    address : str
    website : str
    rating : float
    folder_id: Optional[str] = None

class GetLeadsPage(BaseModel):
    leads: list[GetLeads]
    total: int
    limit: int
    page: int
    total_pages: int    