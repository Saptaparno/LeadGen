from middleware.auth import get_current_user
from models.LeadRequest import LeadRequest
from models.LeadResponse import LeadResponse
from controllers.LeadGenerationController import handle_lead_request    
from fastapi import APIRouter, Depends, HTTPException
from config.db import db_client
from bson import ObjectId

lead_router = APIRouter()

@lead_router.post("/generate-lead", response_model=LeadResponse)
async def generate_lead_endpoint(lead_request: LeadRequest, current_user: str = Depends(get_current_user)) -> LeadResponse:
    try:
        lead_response = await handle_lead_request(lead_request)
        db = db_client.get_db_client().leads
        collection = db["credentials"]
        counter = await collection.find_one({"_id": ObjectId("69eca80975d02f9456c48008")})
        if counter.get("counter") > 0:
            await collection.update_one({"_id": ObjectId("69eca80975d02f9456c48008")}, {"$inc": {"counter": -1}})
            return lead_response
        else:
            return(f"Error: {counter.get('counter')} - Resource exhausted")
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))             
             
    