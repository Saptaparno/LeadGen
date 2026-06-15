from middleware.auth import get_current_user
from models.LeadRequest import LeadRequestBody
from models.LeadResponse import LeadResponseBody
from controllers.LeadGenerationController import handle_lead_request
from fastapi import APIRouter, Depends, HTTPException
from config.db import db_client
from bson import ObjectId

lead_router = APIRouter()

@lead_router.post("/generate-lead", response_model=LeadResponseBody)
async def generate_lead_endpoint(lead_request_body: LeadRequestBody, current_user: str = Depends(get_current_user)) -> LeadResponseBody:
    try:
        db = db_client.get_db_client().leads
        collection = db["credentials"]
        counter = await collection.find_one({"_id": ObjectId("69eca80975d02f9456c48008")})
        if counter.get("counter") >= len(lead_request_body.data):
            lead_response = await handle_lead_request(lead_request_body)
            await collection.update_one({"_id": ObjectId("69eca80975d02f9456c48008")}, {"$inc": {"counter": -len(lead_request_body.data)}})
            return lead_response
        else:
            raise HTTPException(status_code=429, detail="Resource exhausted")
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))             
             
     