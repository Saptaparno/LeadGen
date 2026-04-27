from models.LeadRequest import LeadRequest
from models.LeadResponse import LeadResponse
from services.LeadGenerationService import generate_lead
from config.db import db_client
import os
from dotenv import load_dotenv  

load_dotenv()

MONGO_URL=os.getenv("MONGO_URL")

async def handle_lead_request(lead_request: LeadRequest) -> LeadResponse:
    try:
            lead_response = await generate_lead(lead_request)
            db = db_client.get_db_client().leads
            collection = db["generated_leads"]
            for lead in lead_response.leads:
                await collection.update_one(
                    {"name": lead.name},
                    {"$setOnInsert": lead.dict()},
                    upsert=True,
                )
            return lead_response
    except Exception as e:
        raise ValueError(f"Error occurred: {e}")
