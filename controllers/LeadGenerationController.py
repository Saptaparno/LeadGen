from pymongo import ReturnDocument

from config.db import db_client
from models.LeadRequest import LeadRequestBody
from models.LeadResponse import Lead, LeadResponse, LeadResponseBody
from services.LeadGenerationService import generate_lead


async def handle_lead_request(lead_request_body: LeadRequestBody) -> LeadResponseBody:
    try:
        lead_responses = await generate_lead(lead_request_body.data)
        db = db_client.get_db_client().leads
        collection = db["generated_leads"]
        saved_data: list[LeadResponse] = []
        for lead_response in lead_responses.data:
            saved_leads: list[Lead] = []
            for lead in lead_response.leads:
                doc = await collection.find_one_and_update(
                    {"name": lead.name},
                    {"$setOnInsert": lead.model_dump(exclude={"lead_id"})},
                    upsert=True,
                    return_document=ReturnDocument.AFTER,
                )
                if doc is None:
                    raise ValueError("Failed to read back saved lead")
                saved_leads.append(Lead(
                    lead_id=str(doc.get("_id")) if doc.get("_id") is not None else None,
                    name=doc.get("name", ""),
                    phone_number=doc.get("phone_number", ""),
                    address=doc.get("address", ""),
                    website=doc.get("website", ""),
                    rating=doc.get("rating", 0),
                    location=doc.get("location", ""),
                    sector=doc.get("sector", ""),
                    sub_sector=doc.get("sub_sector", ""),
                ))
            saved_data.append(LeadResponse(leads=saved_leads))
        return LeadResponseBody(data=saved_data)
    except Exception as e:
        raise ValueError(f"Error occurred: {e}")
