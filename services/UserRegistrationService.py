from models.UserDetails import UserDetails
from config.db import db_client
from passlib.context import CryptContext
from fastapi import HTTPException

pwd_context = CryptContext(schemes=["bcrypt_sha256"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

async def register_user(user_details: UserDetails) -> str:
    try:
        db = db_client.get_db_client().leads
        collection = db["users"]
        if not await collection.find_one({"$or": [{"username": user_details.username}, {"email": user_details.email}]}):
            await collection.insert_one({
                "username": user_details.username,
                "email": user_details.email,
                "password": hash_password(user_details.password),
                "folders": user_details.folders,
            })
            return (f"User {user_details.username} registered successfully")
        else:
            raise HTTPException(status_code=401, detail="Username or email already exists")
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))
    