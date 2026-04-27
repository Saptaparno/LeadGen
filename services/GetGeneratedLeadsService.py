from config.db import db_client
from models.GetLeads import GetLeads
from models.GetLeadsPage import GetLeadsPage
import re


async def get_generated_leads(
    search: str | None = None,
    min_rating: float | None = None,
    max_rating: float | None = None,
    skip: int = 0,
    limit: int = 20,
) -> GetLeadsPage:
    try:
        db = db_client.get_db_client().leads
        collection = db["generated_leads"]
        leads = []
        filters = []
        if search:
            safe_q = re.escape(search)
            filters.append(
                {
                    "$or": [
                        {"name": {"$regex": safe_q, "$options": "i"}},
                        {"phone_number": {"$regex": safe_q, "$options": "i"}},
                        {"address": {"$regex": safe_q, "$options": "i"}},
                        {"website": {"$regex": safe_q, "$options": "i"}},
                    ]
                }
            )

        if min_rating is not None or max_rating is not None:
            rating_range: dict[str, float] = {}
            if min_rating is not None:
                rating_range["$gte"] = min_rating
            if max_rating is not None:
                rating_range["$lte"] = max_rating
            filters.append({"rating": rating_range})

        mongo_filter = filters[0] if len(filters) == 1 else ({"$and": filters} if filters else {})

        safe_skip = max(skip, 0)
        safe_limit = min(max(limit, 1), 200)

        total = await collection.count_documents(mongo_filter)
        total_pages = (total + safe_limit - 1) // safe_limit if total else 0
        page = (safe_skip // safe_limit) + 1 if total_pages else 0

        cursor = collection.find(mongo_filter).skip(safe_skip).limit(safe_limit)
        async for lead in cursor:
            leads.append(GetLeads(
                name=lead.get("name", ""),
                phone_number=lead.get("phone_number", ""),
                address=lead.get("address", ""),
                website=lead.get("website", ""),
                rating=lead.get("rating", 0)
            ))
        return GetLeadsPage(
            leads=leads,
            total=total,
            skip=safe_skip,
            limit=safe_limit,
            page=page,
            total_pages=total_pages,
        )
    except Exception as e:
        raise ValueError(f"Error occurred: {e}")