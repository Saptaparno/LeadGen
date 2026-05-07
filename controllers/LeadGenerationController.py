from pymongo import ReturnDocument

from config.db import db_client
from models.LeadRequest import LeadRequest
from models.GetLeads import GetLeads, GetLeadsPage
from services.GetGeneratedLeadsService import mongo_document_to_get_leads
from services.LeadGenerationService import generate_lead


async def handle_lead_request(lead_request: LeadRequest) -> GetLeadsPage:
    try:
        lead_response = await generate_lead(lead_request)
        db = db_client.get_db_client().leads
        collection = db["generated_leads"]
        saved_leads: list[GetLeads] = []
        for lead in lead_response.leads:
            doc = await collection.find_one_and_update(
                {"name": lead.name},
                {"$setOnInsert": lead.model_dump()},
                upsert=True,
                return_document=ReturnDocument.AFTER,
            )
            if doc is None:
                raise ValueError("Failed to read back saved lead")
            saved_leads.append(mongo_document_to_get_leads(doc))
        n = len(saved_leads)
        return GetLeadsPage(
            leads=saved_leads,
            total=n,
            limit=n if n else 20,
            page=1,
            total_pages=1 if n else 0,
        )
    except Exception as e:
        raise ValueError(f"Error occurred: {e}")
