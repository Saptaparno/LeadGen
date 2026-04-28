from models.GetLeadsPage import GetLeadsPage
from controllers.GetGeneratedLeadController import handle_get_leads_request
from fastapi import APIRouter

getleads_router = APIRouter()

@getleads_router.get("/leads", response_model=GetLeadsPage)
async def read_leads(
    search: str | None = None,
    min_rating: float | None = None,
    max_rating: float | None = None,
    page: int = 1,
    limit: int = 20,
):
    try:
        return await handle_get_leads_request(search, min_rating, max_rating, page, limit)
    except Exception as e:
        raise ValueError(f"Error occurred: {e}")