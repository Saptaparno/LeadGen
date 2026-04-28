from models.UserDetails import UserDetails
from controllers.UserRegistrationController import handle_user_registration_request
from fastapi import APIRouter

user_registration_router = APIRouter()

@user_registration_router.post("/register", response_model=str)
async def register_user_endpoint(user_details: UserDetails) -> str:
    return await handle_user_registration_request(user_details)