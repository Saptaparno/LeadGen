from dotenv import load_dotenv
import os
from motor.motor_asyncio import AsyncIOMotorClient

load_dotenv()

MONGO_URL=os.getenv("MONGO_URL")

class DatabaseClient:
    @staticmethod
    def get_db_client():
        if MONGO_URL:
            client = AsyncIOMotorClient(MONGO_URL)
            return client
        else:
            raise ValueError("MONGO_URL is not set in the environment variables.")
        
db_client = DatabaseClient()        
