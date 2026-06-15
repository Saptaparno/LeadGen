from pydantic import BaseModel

class LeadRequest(BaseModel):
    name: list[str]
    location: list[str]
    sector: list[str]
    sub_sector: list[str]
    request_rating: list[str]

class LeadRequestBody(BaseModel):
    data: list[LeadRequest]
