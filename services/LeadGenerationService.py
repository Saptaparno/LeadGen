import os
import asyncio
from dotenv import load_dotenv
from bson import ObjectId
from models.LeadRequest import LeadRequest
from models.LeadResponse import Lead, LeadResponse, LeadResponseBody
from config.db import db_client
import httpx

load_dotenv()

async def _generate_single_lead(client: httpx.AsyncClient, lead_request: LeadRequest, url: str, key: str, fieldmask: str) -> LeadResponse:
    response = await client.post(url = url,
        headers={"Content-Type":"application/json", 
        "X-Goog-Api-Key":key, 
        "X-Goog-FieldMask":fieldmask},
        json ={"textQuery": f"Find me {', '.join(lead_request.name)} in {', '.join(lead_request.location)} at {', '.join(lead_request.sub_sector)}, {', '.join(lead_request.sector)} with {', '.join(lead_request.request_rating)} rating."})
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
                    location=", ".join(lead_request.location),
                    sector=", ".join(lead_request.sector),
                    sub_sector=", ".join(lead_request.sub_sector)
                )
        )
        return LeadResponse(leads=leads)
    else:
        raise ValueError(f"Places API error: {response.status_code} - {response.text}")

async def generate_lead(lead_requests: list[LeadRequest])-> LeadResponseBody:
    db=db_client.get_db_client().leads
    collection = db["credentials"]
    credentials = await collection.find_one({"_id": ObjectId("69eca80975d02f9456c48008")}, {})
    URL=os.getenv("PLACES_API")
    KEY= credentials.get("places_api_key", "") or os.getenv("PLACES_API_KEY")
    FIELDMASK=os.getenv("FIELDMASK")
    try:
        async with httpx.AsyncClient() as client:
            results = await asyncio.gather(*[
                _generate_single_lead(client, lead_request, URL, KEY, FIELDMASK)
                for lead_request in lead_requests
            ])
    except Exception as e:
            raise ValueError(f"Error: {e}")
    return LeadResponseBody(data=results)
