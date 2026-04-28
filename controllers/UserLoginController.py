from services.UserLoginService import login_user
from models.UserDetails import UserLoginRequest, UserLoginResponse
 

async def handle_user_login_request(user_login_request: UserLoginRequest) ->UserLoginResponse:
    return await login_user(user_login_request)