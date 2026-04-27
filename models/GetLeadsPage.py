from pydantic import BaseModel
from models.GetLeads import GetLeads


class GetLeadsPage(BaseModel):
    leads: list[GetLeads]
    total: int
    skip: int
    limit: int
    page: int
    total_pages: int
