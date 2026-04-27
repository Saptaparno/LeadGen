from models.GetLeads import GetLeads
from models.GetLeadsPage import GetLeadsPage
from services.GetGeneratedLeadsService import get_generated_leads

async def handle_get_leads_request(
    search: str | None = None,
    min_rating: float | None = None,
    max_rating: float | None = None,
    skip: int = 0,
    limit: int = 20,
) -> GetLeadsPage:
    try:
        return await get_generated_leads(search, min_rating, max_rating, skip, limit)
    except Exception as e:
        raise ValueError(f"Error occurred: {e}")