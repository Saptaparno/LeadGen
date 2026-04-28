from models.UserDetails import UserDetails
from services.UserRegistrationService import register_user

async def handle_user_registration_request(user_details: UserDetails) -> bool:
    return await register_user(user_details)