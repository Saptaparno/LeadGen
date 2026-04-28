from models.UserDetails import UserLoginRequest, UserLoginResponse
from config.db import db_client
from passlib.context import CryptContext
from middleware.auth import create_access_token
from fastapi import HTTPException

pwd_context = CryptContext(schemes=["bcrypt_sha256"], deprecated="auto")

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

async def login_user(user_login_request: UserLoginRequest) -> UserLoginResponse:
    try:
        db = db_client.get_db_client().leads
        collection = db["users"]
        query = {
            "$or": [
                {"username": user_login_request.username},
                {"email": user_login_request.email}
            ]
        }
        user = await collection.find_one(query)
        if user and verify_password(user_login_request.password, user["password"]):
                token_data = {
                    "username": user["username"],
                    "email": user["email"]
                }
                token = create_access_token(token_data)
                return UserLoginResponse(
                    message="Login successful",
                    username=user["username"],
                    email=user["email"],
                    token=token)
        else:   
            raise HTTPException(status_code=401, detail="Invalid username, email, or password")
    except Exception as e:
        raise HTTPException(status_code=401, detail=f"Error occurred while logging in user: {e}")


        