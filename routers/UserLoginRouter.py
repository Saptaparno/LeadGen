from controllers.UserLoginController import handle_user_login_request
from fastapi import APIRouter
from models.UserDetails import UserLoginRequest, UserLoginResponse

user_login_router = APIRouter()

@user_login_router.post("/login", response_model=UserLoginResponse)
async def login(user_login_request: UserLoginRequest) -> UserLoginResponse:
    return await handle_user_login_request(user_login_request)