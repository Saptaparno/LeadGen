import os
from dotenv import load_dotenv
from bson import ObjectId
from models.LeadRequest import LeadRequest
from models.LeadResponse import Lead, LeadResponse
from config.db import db_client
import httpx

load_dotenv()

async def generate_lead(lead_request: LeadRequest)-> LeadResponse:
    db=db_client.get_db_client().leads
    collection = db["credentials"]
    credentials = await collection.find_one({"_id": ObjectId("69eca80975d02f9456c48008")}, {})
    URL=os.getenv("PLACES_API")
    KEY= credentials.get("places_api_key", "") or os.getenv("PLACES_API_KEY")
    FIELDMASK=os.getenv("FIELDMASK")
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(url = URL,
                headers={"Content-Type":"application/json", 
                "X-Goog-Api-Key":KEY, 
                "X-Goog-FieldMask":FIELDMASK},
                json ={"textQuery": f"Find me {lead_request.name} in {lead_request.location} at {lead_request.sub_sector}, {lead_request.sector} with {lead_request.request_rating} rating."})
    except Exception as e:
            raise ValueError(f"Error: {e}")
    if response.status_code == 200:
        places = response.json().get("places", [])
        leads = []
        for place in places:
            leads.append(
                Lead(
                    name=place.get("displayName", {}).get("text", ""),
                    phone_number=place.get("nationalPhoneNumber", ""),
                    address=place.get("formattedAddress", ""),
                    website=place.get("websiteUri", ""),
                    rating=place.get("rating", 0),
                    location=lead_request.location,
                    sector=lead_request.sector,
                    sub_sector=lead_request.sub_sector
                )
        )
        return LeadResponse(leads=leads)
    else:
        raise ValueError(f"Places API error: {response.status_code} - {response.text}")